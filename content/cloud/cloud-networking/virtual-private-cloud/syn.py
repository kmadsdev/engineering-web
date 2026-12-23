# Builds the SYN of the running example inside VXLAN, byte by byte. Run: python3 syn.py
import struct, ipaddress as ip
def csum(b):
    s = sum(struct.unpack(f"!{len(b)//2}H", b)); s = (s & 65535) + (s >> 16); return ~(s + (s >> 16)) & 65535
def ipv4(src, dst, proto, body, ttl, ident):
    h = lambda c: struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(body), ident, 0x4000, ttl, proto, c, ip.ip_address(src).packed, ip.ip_address(dst).packed)
    return h(csum(h(0))) + body
mac = lambda s: bytes.fromhex(s.replace(":", ""))
opts = bytes.fromhex("020423010402080a0000000100000000" "01030307")           # MSS 8961, SACK, timestamp, scale 7
tcp = lambda c: struct.pack("!HHIIBBHHH", 41822, 5432, 0x7731, 0, 0xA0, 2, 62727, c, 0) + opts
a, b = "10.40.12.7", "10.40.96.15"
pseudo = ip.ip_address(a).packed + ip.ip_address(b).packed + struct.pack("!BBH", 0, 6, 40)
inner_ip = ipv4(a, b, 6, tcp(csum(pseudo + tcp(0))), 64, 0x1D01)
# as delivered: from the router of subnet 10.40.96.0/20 to the database
inner = mac("02:00:00:00:96:15") + mac("02:00:00:00:96:01") + b"\x08\x00" + inner_ip
vxlan = struct.pack("!II", 0x08000000, 5140 << 8)
udp = struct.pack("!HHHH", 51966, 4789, 8 + len(vxlan) + len(inner), 0)
outer_ip = ipv4("172.16.4.21", "172.18.9.40", 17, udp + vxlan + inner, 63, 0x0001)
frame = mac("02:aa:00:00:00:01") + mac("02:aa:00:00:04:21") + b"\x08\x00" + outer_ip
at = 0
for name, n in (("outer Ethernet", 14), ("outer IPv4", 20), ("outer UDP", 8), ("VXLAN", 8), ("inner Ethernet", 14), ("inner IPv4", 20), ("inner TCP", 20), ("TCP options", 20)):
    print(f"{at:3} {name:15}{frame[at:at+n].hex(' ')}"); at += n
print("frame", len(frame), "bytes, guest sent", len(inner), "bytes, added", len(frame) - len(inner))
