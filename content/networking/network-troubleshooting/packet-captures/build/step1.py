# Step 1: write a capture file with one packet in it, and print all its bytes.
# Run: python3 step1.py
import os
import struct
import tempfile

CLIENT, SERVER = ("192.0.2.10", 51000), ("198.51.100.80", 80)       # addresses for documentation
START = 1798611600                                                  # 30 December 2026, 06:20:00 UTC


def fold(data):                                                     # the checksum of IP and TCP, not yet inverted
    data += bytes(len(data) % 2)
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return total


def packet(source, to, seq, ack, flags, data=b"", options=b"", window=502, number=0):
    a, b = (bytes(map(int, address.split("."))) for address, port in (source, to))
    tcp = struct.pack("!HHIIBBHHH", source[1], to[1], seq, ack, (20 + len(options)) << 2, flags, window, 0, 0)
    tcp += options + data
    check = 0xFFFF - fold(a + b + struct.pack("!HH", 6, len(tcp)) + tcp)
    ip = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(tcp), number, 0x4000, 64, 6, 0, a, b)
    ip = ip[:10] + struct.pack("!H", 0xFFFF - fold(ip)) + ip[12:]
    macs = bytes.fromhex("00005e005301 00005e005310" if source == CLIENT else "00005e005310 00005e005301")
    return macs + b"\x08\x00" + ip + tcp[:16] + struct.pack("!H", check) + tcp[18:]


def write(name, records, snap=262144):
    with open(name, "wb") as file:
        file.write(struct.pack("<IHHIIII", 0xA1B2C3D4, 2, 4, 0, 0, snap, 1))
        for time, frame in records:                                 # time in microseconds
            kept = frame[:snap]
            file.write(struct.pack("<IIII", time // 10**6, time % 10**6, len(kept), len(frame)) + kept)


HELLO = bytes.fromhex("020405b4 0402 080a 00001000 00000000 01 030307")  # the options of the first packet
SYN = packet(CLIENT, SERVER, 1000, 0, 0x02, options=HELLO, window=64240, number=7)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        name = os.path.join(folder, "one.pcap")
        write(name, [(START * 10**6 + 250000, SYN)])
        data = open(name, "rb").read()
    print(len(data), "bytes: 24 for the file, 16 for the line,", len(SYN), "for the packet")
    for at in [0, 16, *range(24, len(data), 16)]:
        end = 24 if at == 16 else at + 16
        print(f"{at:3}  {data[at:end].hex(' ')}")
