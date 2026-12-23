"""One ping, byte by byte. Run: python3 echo.py   (macOS, or Linux if net.ipv4.ping_group_range allows it)"""
import socket, struct, time

def checksum(data):                         # RFC 1071: add 16-bit words, fold the carry, invert
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF

def request(ident, seq, sec, usec):         # 8 bytes of header, 16 of time, 40 of filling
    body = struct.pack("!QQ", sec, usec) + bytes(range(0x10, 0x38))
    head = struct.pack("!BBHHH", 8, 0, 0, ident, seq)
    return struct.pack("!BBHHH", 8, 0, checksum(head + body), ident, seq) + body

if __name__ == "__main__":
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_ICMP)
    s.settimeout(2)
    for seq in range(1, 4):                 # the first two wake everything up
        t = time.time_ns() // 1000
        sent = request(0x1A2B, seq, t // 1_000_000, t % 1_000_000)
        s.sendto(sent, ("127.0.0.1", 0))
        while True:
            got = s.recvfrom(2048)[0]
            back = time.time_ns() // 1000
            icmp = got[(got[0] & 15) * 4:] if got[0] >> 4 == 4 else got   # macOS hands over the IP header too
            if icmp[0] == 0:                # 0 = echo reply, 8 would be our own request
                break
    assert checksum(sent) == 0 and icmp[4:] == sent[4:]
    sec, usec = struct.unpack("!QQ", icmp[8:24])
    for name, data in (("sent", sent), ("got ", icmp)):
        for i in range(0, 64, 16):
            print(name if i == 0 else "    ", f"{i:02d}", data[i:i + 16].hex(" ", 2))
    print(f"time in the packet {sec}.{usec:06d}, clock now {back // 1_000_000}.{back % 1_000_000:06d}")
    print(f"64 bytes from 127.0.0.1: icmp_seq={seq} time={(back - sec * 1_000_000 - usec) / 1000:.3f} ms")
