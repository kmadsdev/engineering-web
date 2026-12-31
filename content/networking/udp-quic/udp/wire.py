# The DNS question of this page and its answer, byte by byte, with true checksums. Run: python3 wire.py, or: python3 wire.py sum
import socket
import struct
import sys


def fold(data):
    """Sum of all 16-bit words, before and after the carry is added back."""
    data += b"\0" * (len(data) % 2)
    raw = total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total > 0xffff:
        total = (total & 0xffff) + (total >> 16)
    return raw, total


def datagram(src, sport, dst, dport, payload):
    pseudo = socket.inet_aton(src) + socket.inet_aton(dst) + struct.pack("!BBH", 0, 17, 8 + len(payload))
    head = struct.pack("!HHHH", sport, dport, 8 + len(payload), 0)
    raw, total = fold(pseudo + head + payload)
    checksum = (0xffff - total) or 0xffff
    return head[:6] + struct.pack("!H", checksum) + payload, (fold(pseudo)[0], fold(head)[0], fold(payload)[0], raw, total, checksum)


def packet(src, dst, ident, body):
    head = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(body), ident, 0x4000, 64, 17, 0, socket.inet_aton(src), socket.inet_aton(dst))
    return head[:10] + struct.pack("!H", 0xffff - fold(head)[1]) + head[12:] + body


def dump(data):
    for i in range(0, len(data), 16):
        row = data[i:i + 16]
        print(f"{i:04x}  {row.hex(' '):47}  {''.join(chr(b) if 32 <= b < 127 else '.' for b in row)}")


CLIENT, SERVER, NAT = ("192.0.2.10", 51000), ("198.51.100.53", 53), ("203.0.113.7", 40000)
name = b"\x03www\x06photos\x07example\0" + struct.pack("!HH", 1, 1)
question = struct.pack("!6H", 0x1a2b, 0x0100, 1, 0, 0, 0) + name
answer = struct.pack("!6H", 0x1a2b, 0x8180, 1, 1, 0, 0) + name + struct.pack("!HHHIH4s", 0xc00c, 1, 1, 300, 4, socket.inet_aton("198.51.100.80"))
q, parts = datagram(*CLIENT, *SERVER, question)
a, _ = datagram(*SERVER, *CLIENT, answer)
behind, _ = datagram(*NAT, *SERVER, question)
assert parts[5] == 0xc2ef and behind[6:8].hex() == "73ea" and (len(question), len(answer)) == (36, 52)

if sys.argv[1:] == ["sum"]:
    for label, value in zip(("pseudo-header", "UDP header", "payload", "together", "carry added", "inverted"), parts):
        print(f"{label:14}{value:6x}")
    print("behind the NAT", behind[6:8].hex())
    swapped = question[:12] + question[14:16] + question[12:14] + question[16:]
    print("two words of the name swapped:", datagram(*CLIENT, *SERVER, swapped)[0][6:8].hex())
elif __name__ == "__main__":
    print("question")
    dump(packet(CLIENT[0], SERVER[0], 0x04d2, q))
    print("answer")
    dump(packet(SERVER[0], CLIENT[0], 0x91c3, a))
