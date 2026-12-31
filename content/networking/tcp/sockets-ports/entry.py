# One connection as the kernel writes it down: header bytes, hash, slot, the line in /proc/net/tcp.
# Run: python3 entry.py, or python3 entry.py million (6 s): 50,000 clients with 20 ports each
import collections, ipaddress, struct, sys
M = 0xFFFFFFFF
SLOTS, SECRET = 524_288, 0x5EED0042           # the kernel's secret is drawn at boot, this one is set

def rol(x, n): return ((x << n) | (x >> (32 - n))) & M

def jhash3(a, b, c, seed):                    # include/linux/jhash.h, Linux 6.18
    init = (seed + 0xDEADBEEF + 12) & M
    a, b, c = (a + init) & M, (b + init) & M, (c + init) & M
    c ^= b; c = (c - rol(b, 14)) & M
    a ^= c; a = (a - rol(c, 11)) & M
    b ^= a; b = (b - rol(a, 25)) & M
    c ^= b; c = (c - rol(b, 16)) & M
    a ^= c; a = (a - rol(c, 4)) & M
    b ^= a; b = (b - rol(a, 14)) & M
    c ^= b; c = (c - rol(b, 24)) & M
    return c

def word(address): return struct.unpack("<I", ipaddress.ip_address(address).packed)[0]    # as x86 and Arm read it
def swap(port): return struct.unpack("<H", struct.pack(">H", port))[0]                     # network order, read by them
def ehash(local, lport, far, fport): return (lport + jhash3(word(local), word(far), swap(fport), SECRET)) & M     # inet_ehashfn

if __name__ == "__main__":
    here = ("198.51.100.80", 443)
    if sys.argv[1:] == ["million"]:
        l, first, slots = word(here[0]), int(ipaddress.ip_address("100.64.0.1")), collections.Counter()
        for n in range(50_000):
            far = struct.unpack("<I", struct.pack(">I", first + n))[0]
            for port in range(40_000, 40_000 + 40, 2):
                slots[(443 + jhash3(l, far, swap(port), SECRET)) % SLOTS] += 1
        lengths = collections.Counter(slots.values()); lengths[0] = SLOTS - len(slots)
        for n in range(8): print(f"{n} sockets in the slot  {lengths[n]:>7,} slots  {lengths[n] / SLOTS:6.1%}")
        print(f"longest list {max(lengths)}, sockets read until the right one: {sum(k * n * (n + 1) / 2 for n, k in lengths.items()) / 1e6:.2f} on average")
    else:
        for who, port in ("192.0.2.10", 51000), ("192.0.2.33", 40004), ("192.0.2.33", 40005), ("192.0.2.33", 40006):
            h = ehash(*here, who, port)
            print(f"{who}:{port}  header {struct.pack('>HH', port, here[1]).hex(' ')}  hash {h:08x}  slot {h % SLOTS:>7,}")
        print("/proc/net/tcp:", f"{word(here[0]):08X}:{here[1]:04X} {word('192.0.2.10'):08X}:{51000:04X} 01")
