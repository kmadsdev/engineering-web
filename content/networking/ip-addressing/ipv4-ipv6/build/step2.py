# Step 2: the same first packet to Boris's shop, once behind each header.
# Run: python3 step2.py
from step1 import read4, read6, show

def checksum(data):
    total = sum(int.from_bytes(data[i:i + 2], "big") for i in range(0, len(data), 2))
    while total > 0xffff:
        total = (total & 0xffff) + (total >> 16)
    return total ^ 0xffff

def header4(src, dst, length, ttl=64, ident=0x5b21, flags=0x40):
    def build(check):
        return (bytes([0x45, 0]) + (20 + length).to_bytes(2, "big") + ident.to_bytes(2, "big")
                + bytes([flags, 0, ttl, 6]) + check.to_bytes(2, "big")
                + src.to_bytes(4, "big") + dst.to_bytes(4, "big"))
    return build(checksum(build(0)))

def header6(src, dst, length, hops=64, label=0x2c5d1):
    return ((6 << 28 | label).to_bytes(4, "big") + length.to_bytes(2, "big")
            + bytes([6, hops]) + src.to_bytes(16, "big") + dst.to_bytes(16, "big"))

def syn(src, dst, width, mss):                  # width: 4 or 16 bytes per address
    def build(check):
        return (bytes.fromhex("c73801bb 3a7f10c4 00000000 a002faf0") + check.to_bytes(2, "big")
                + bytes.fromhex("0000 0204") + mss.to_bytes(2, "big")
                + bytes.fromhex("0402080a 0a3c5e10 00000000 01030307"))
    pseudo = src.to_bytes(width, "big") + dst.to_bytes(width, "big") + bytes([0, 6, 0, 40])
    return build(checksum(pseudo + build(0)))

def packet4(src="192.0.2.10", dst="198.51.100.80"):
    src, dst = read4(src), read4(dst)
    return header4(src, dst, 40) + syn(src, dst, 4, 1460)

def packet6(src="2001:db8:20::10", dst="2001:db8:80::80"):
    src, dst = read6(src), read6(dst)
    return header6(src, dst, 40) + syn(src, dst, 16, 1440)

def unpack(p):                                  # the first four bits decide everything
    if p[0] >> 4 == 4:
        size = (p[0] & 15) * 4
        return dict(version=4, header=size, payload=int.from_bytes(p[2:4], "big") - size, lives=p[8],
                    inside=p[9], src=show(4, int.from_bytes(p[12:16], "big")),
                    dst=show(4, int.from_bytes(p[16:20], "big")), check="%04x" % int.from_bytes(p[10:12], "big"))
    if p[0] >> 4 == 6:
        return dict(version=6, header=40, payload=int.from_bytes(p[4:6], "big"), lives=p[7],
                    inside=p[6], src=show(6, int.from_bytes(p[8:24], "big")),
                    dst=show(6, int.from_bytes(p[24:40], "big")), check="none")
    raise ValueError("neither 4 nor 6")

def dump(p):
    for i in range(0, len(p), 16):
        print("  %02d  %s" % (i, " ".join(p[j:j + 2].hex() for j in range(i, min(i + 16, len(p)), 2))))

if __name__ == "__main__":
    four, six = packet4(), packet6()
    assert checksum(four[:20]) == 0             # a whole header adds up to ffff
    for p in (four, six):
        print("IPv%d, %d bytes" % (p[0] >> 4, len(p)))
        dump(p)
    a, b = unpack(four), unpack(six)
    print("%-8s %-16s %s" % ("", "IPv4", "IPv6"))
    for name in a:
        print("%-8s %-16s %s" % (name, a[name], b[name]))
