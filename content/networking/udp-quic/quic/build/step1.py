# Step 1: one packet with sheets of three folders, sent over a real UDP socket.
# Run: python3 step1.py
# Nothing is encrypted here. In real QUIC everything behind the connection ID is sealed.
import socket

def put(n):                                            # a number in 1, 2, 4 or 8 bytes
    for mark, size in enumerate((1, 2, 4, 8)):
        if n < 1 << 8 * size - 2:
            return (n | mark << 8 * size - 2).to_bytes(size, "big")
    raise ValueError("number too large")

def take(data, at):                                    # the way back: number, next position
    if at >= len(data): raise ValueError("cut off")
    size = 1 << (data[at] >> 6)
    if at + size > len(data): raise ValueError("cut off")
    return int.from_bytes(data[at:at + size], "big") & (1 << 8 * size - 2) - 1, at + size

def sheet(stream, offset, data, end=False):            # STREAM frame: which folder, which place, how long
    return bytes([0x0f if end else 0x0e]) + put(stream) + put(offset) + put(len(data)) + data

def packet(cid, number, frames):                       # short header: 1 byte, connection ID, packet number
    return b"\x43" + cid + number.to_bytes(4, "big") + frames

def read(data):                                        # packet -> connection ID, number, list of frames
    if len(data) < 13 or data[0] != 0x43: raise ValueError("not one of our packets")
    cid, number, at, frames = data[1:9], int.from_bytes(data[9:13], "big"), 13, []
    while at < len(data):
        kind, at = data[at], at + 1
        if kind in (0x0e, 0x0f):
            stream, at = take(data, at)
            offset, at = take(data, at)
            size, at = take(data, at)
            if at + size > len(data): raise ValueError("cut off")
            frames.append(("sheet", stream, offset, data[at:at + size], kind == 0x0f)); at += size
        elif kind == 0x02:                             # ACK: largest, delay, ranges, first range, then gap and length
            largest, at = take(data, at)
            _, at = take(data, at)
            count, at = take(data, at)
            length, at = take(data, at)
            ranges = [(largest - length, largest)]
            for _ in range(count):
                gap, at = take(data, at)
                length, at = take(data, at)
                top = ranges[-1][0] - gap - 2
                ranges.append((top - length, top))
            if ranges[-1][0] < 0: raise ValueError("a range below 0")
            frames.append(("ack", ranges))
        elif kind in (0x1a, 0x1b):                     # PATH_CHALLENGE, PATH_RESPONSE: 8 random bytes
            if at + 8 > len(data): raise ValueError("cut off")
            frames.append(("test" if kind == 0x1a else "tested", data[at:at + 8])); at += 8
        elif kind != 0x00:                             # 0x00 is PADDING
            raise ValueError(f"unknown frame {kind:#x}")
    return cid, number, frames

FOLDERS = {0: "visas", 4: "trade", 8: "party"}

if __name__ == "__main__":
    phone, server = (socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in range(2))
    for s in (phone, server): s.bind(("127.0.0.1", 0)); s.settimeout(2)
    frames = sheet(0, 1000, b"visas, sheet 3") + sheet(4, 1000, b"trade, sheet 3")
    server.sendto(packet(bytes.fromhex("5e1f000000000001"), 7, frames), phone.getsockname())
    data = phone.recv(2048)
    print(len(data), "bytes:", data[:13].hex(), data[13:20].hex(), "...")
    cid, number, frames = read(data)
    print("connection", cid.hex(), "packet", number)
    for _, stream, offset, text, _ in frames:
        print(f"  stream {stream} ({FOLDERS[stream]}) from byte {offset}: {text.decode()}")
