# One packet that was marked instead of thrown away: the bytes before and after the router, and the answer.
# Run: python3 wire.py
import socket, struct

def checksum(data):
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xffff) + (total >> 16)
    return ~total & 0xffff

def ip(source, target, length, ecn, number, ttl):
    head = lambda check: struct.pack("!BBHHHBBH4s4s", 0x45, ecn, length, number, 0x4000, ttl, 6, check,
                                     socket.inet_aton(source), socket.inet_aton(target))
    return head(checksum(head(0)))

def flags(*names):
    return sum(1 << "FIN SYN RST PSH ACK URG ECE CWR AE".split().index(n) for n in names)

SERVER, CLIENT = "198.51.100.80", "192.0.2.10"
before = ip(SERVER, CLIENT, 1500, 0b10, 0x37a1, 57)
after = ip(SERVER, CLIENT, 1500, 0b11, 0x37a1, 56)
print("into the router  ", before.hex(" ", 2))
print("out of the router", after.hex(" ", 2))
assert checksum(before) == checksum(after) == 0
print("second byte: 02 = 10 in bits, ECT(0), I can read marks. 03 = 11 in bits, CE, there is a queue")
print(f"flags of the answer  {flags('ACK', 'ECE'):02x} = ACK + ECE, every ACK until ...")
print(f"flags of the sender  {flags('ACK', 'CWR'):02x} = ACK + CWR, I have reduced my window")
print(f"flags of the first two packets  {flags('SYN', 'ECE', 'CWR'):02x} = SYN + ECE + CWR, {flags('SYN', 'ACK', 'ECE'):02x} = SYN + ACK + ECE")
