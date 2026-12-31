# The same first packet (SYN) in four forms, and the note about the client in two. Run: python3 packets.py
import socket, struct
from walk import NODE, PROXY
ip = socket.inet_aton

def checksum(data):
    s = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while s >> 16: s = (s & 0xFFFF) + (s >> 16)
    return ~s & 0xFFFF

def ipv4(src, dst, proto, body, ttl=64, ident=0x1C46):
    h = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(body), ident, 0x4000, ttl, proto, 0, ip(src), ip(dst))
    return h[:10] + struct.pack("!H", checksum(h)) + h[12:] + body

def syn(src, sport, dst, dport):
    options = bytes.fromhex("020405b4 0402 080a 00000001 00000000 01 03030a")    # MSS 1460, SACK, time stamps, scale 10
    t = struct.pack("!HHIIBBHHH", sport, dport, 0x5EED0001, 0, 0xA0, 2, 64240, 0, 0) + options
    pseudo = ip(src) + ip(dst) + struct.pack("!HH", 6, len(t))
    return t[:16] + struct.pack("!H", checksum(pseudo + t)) + t[18:]

def show(title, data, mark=0):
    print(f"{title}: {len(data)} bytes")
    for i in range(0, len(data), 20): print("  " + data[i:i + 20].hex(" ", 2))

VIP, NODE_IP, PROXY_IP = "198.51.100.80", f"10.40.1.{NODE}", f"10.40.2.{PROXY}"
arrives = ipv4("192.0.2.10", VIP, 6, syn("192.0.2.10", 51000, VIP, 443), ttl=51)
rewritten = ipv4("192.0.2.10", PROXY_IP, 6, syn("192.0.2.10", 51000, PROXY_IP, 8443), ttl=50)
wrapped = ipv4(NODE_IP, PROXY_IP, 4, arrives)
gue = struct.pack("!BBH", 0, 4, 0)                                               # version and length 0, IPv4 inside, no flags
in_udp = ipv4(NODE_IP, PROXY_IP, 17, struct.pack("!HHHH", 49170, 6080, 8 + 4 + len(arrives), 0) + gue + arrives)
v1 = f"PROXY TCP4 192.0.2.10 {VIP} 51000 443\r\n".encode()
v2 = b"\r\n\r\n\0\r\nQUIT\n" + bytes([0x21, 0x11]) + struct.pack("!H", 12) + ip("192.0.2.10") + ip(VIP) + struct.pack("!HH", 51000, 443)

if __name__ == "__main__":
    show("1 as it arrives", arrives); show("2 rewritten (DNAT)", rewritten)
    show("3 wrapped (IP in IP)", wrapped); show("4 wrapped (GUE)", in_udp)
    changed = sum(a != b for a, b in zip(arrives, rewritten))
    print(f"form 2 differs from form 1 in {changed} bytes, forms 3 and 4 contain form 1 unchanged: {arrives in wrapped and arrives in in_udp}")
    print(f"largest packet inside, if the cable takes 1,500: {1500 - 20:,} with IP in IP, {1500 - 32:,} with GUE")
    print(f"PROXY protocol 1, {len(v1)} bytes: {v1!r}")
    show("PROXY protocol 2", v2)
    assert checksum(arrives[:20]) == checksum(wrapped[:20]) == 0 and len(wrapped) - len(arrives) == 20 and len(in_udp) - len(arrives) == 32
