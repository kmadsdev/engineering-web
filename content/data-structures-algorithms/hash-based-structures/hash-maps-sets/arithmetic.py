# The arithmetic of the page. python3 arithmetic.py
from math import log2

print("memory of a Swiss table, 17 bytes per slot, limit 7/8")
for n in (900_000, 917_504, 917_505, 1_000_000, 1_835_008, 1_000_000_000):
    slots = 16
    while slots * 7 // 8 < n: slots *= 2
    print(f"  {n:>13,} entries: 2^{int(log2(slots))} slots, load {n / slots:.3f}, {slots * 17 / 2**20:,.1f} MiB, {slots * 17 / n:.1f} bytes per entry")

print("\nload   P(16 full)  groups/miss  false/miss  steps past start  false/hit   (independent slots; linear probing for a hit)")
for a in (0.4375, 0.4768, 0.6, 0.7, 0.8, 0.875):
    full = a**16
    groups = 1 / (1 - full)
    d = (1 / (1 - a) - 1) / 2                  # Knuth: full slots passed before the key, linear probing
    print(f"{a:.4f}   {full:8.5f}  {groups:9.4f}  {groups * 16 * a / 128:10.4f}  {d:12.2f}  {d / 128:12.4f}")

print("\ncache lines per hit, control bytes and slots apart, 16-byte unaligned load, slots of 16 bytes")
for line in (64, 128): print(f"  {line}-byte lines: 1 + 15/{line} + 1 = {2 + 15 / line:.2f}")
print("one group with its slots: Go 8 + 8 x 16 =", 8 + 8 * 16, "bytes, F14 16 + 15 x 16 =", 16 + 15 * 16, "bytes")

print("\nREF-M, cycles of the chain of dependent steps")
fixed = {"hash": 3 * 2 + 2 * 3, "start slot": 1, "compare, mask": 1 + 3, "first bit, address": 2, "key compare": 1}
print(" ", fixed, "sum", sum(fixed.values()))
for name, c, s in (("both in L1", 4, 4), ("both in L3", 50, 50), ("L3 and DRAM", 50, 370), ("both in DRAM", 370, 370)):
    c = max(c, 6)                              # the tag needs 6 cycles to fill a vector register, in parallel
    t = sum(fixed.values()) + c + s
    print(f"  {name}: {sum(fixed.values())} + {c} + {s} = {t} cycles = {t / 3.7:.0f} ns")

print("\nJava, HashMap<Long,Long>, 1,000,000 entries, 2^21 references of 4 bytes")
up8 = lambda b: (b + 7) // 8 * 8
for name, header in (("12-byte header", 12), ("8-byte header", 8)):
    node, long_ = up8(header + 4 * 4), up8(up8(header) + 8)
    print(f"  {name}: node {node} + key {long_} + value {long_} + table {2**21 * 4 / 1e6:.1f} = {node + 2 * long_ + 2**21 * 4 / 1e6:.1f}")
print("std::unordered_map: node 8 + 8 + 16 = 32, buckets 8 each at load <= 1")
print("\nP(a bucket holds 8 at mean 0.5), Poisson:", f"{0.60653066 * 0.5**8 / 40320:.8f}")
print("peak while 2^30 slots grow to 2^31:", 17 + 34, "GiB; Go tables of at most 1024 slots, 896 entries:", f"{-(-10**9 // 896):,}")
for page, name in ((4096, "4 KiB"), (2**21, "2 MiB"), (2**30, "1 GiB")): print(f"2^31 x 17 bytes in {name} pages: {-(-2**31 * 17 // page):,}")
print("perfect hashing, lower bound log2(e) =", round(1 / 0.6931471805599453, 2), "bits per key; 10^9 keys at 2 bits =", 2e9 / 8 / 1e6, "MB")

print("\nbytes per slot, 8-byte key and value, then bytes per entry at the limit and right after doubling")
for name, slot, limit in (("hashbrown, Abseil, Go", 17, 7 / 8), ("F14 value", 256 / 14, 12 / 14), ("Boost flat", 256 / 15, 7 / 8), ("V8 Map", 28, 1), (".NET Dictionary", 28, 1)):
    print(f"  {name}: {slot:.2f}, {slot / limit:.1f}, {2 * slot / limit:.1f}")
v, lsb, msb = 0x1716151413121110, 0x0101010101010101, 0x8080808080808080
x = v ^ lsb * 0x12
print(f"\n8 tags in one register: x = {x:016x}, (x - lsb) & ~x & msb = {(x - lsb) & ~x & msb & (2**64 - 1):016x}")
at = 1700221
print("example: control byte offset in its line:", at % 64, "of 64,", at % 128, "of 128; slots 1700221 and 1700222 in 64-byte lines", at // 4, (at + 1) // 4)
print("G1: array of 2^21 references =", 2**21 * 4 + 16, "bytes, region", 2**23, "-> 2 regions =", 2**24 / 1e6, "MB, map", 32 + 48 + 2**24 / 1e6, "bytes per entry")

print("\nREF-M, the lookup of the example, control bytes in L3, slot in DRAM: cycles and ns when each step ends")
t = 0
for name, c in (("hash", 12), ("start slot, 16 control bytes from L3", 1 + 50), ("compare, mask", 4), ("first bit, address, slot from DRAM", 2 + 370), ("compare the key: other", 1),
                ("clear the bit, next bit, address, slot from L1", 1 + 2 + 4), ("compare the key: equal", 1), ("one wrong branch guess", 13)):
    t += c
    print(f"  {name:<48} + {c:>3} = {t:>3} cycles = {t / 3.7:5.1f} ns")
print("REF-M, 8 slots of 16 bytes in L1, 3 looks: 1 + 3 x (4 + 1) =", 1 + 3 * 5, "cycles =", round(16 / 3.7, 1), "ns")
print("the cloakroom, 400 coats: walk", (1 + 400) / 2, "coats; 1,000 hooks:", round((1 + 1 / (1 - 0.4)) / 2, 2), "hooks per coat,", 400 - sum(range(400)) / 1000, "guests get their own hook")
print("the attack: 58,823 keys with one hash, n(n - 1)/2 =", f"{58823 * 58822 // 2:,}", "comparisons; 2,640 s =", round(2640e9 / (58823 * 58822 / 2)), "ns each;",
      "Tomcat's limit holds", (2**21 + 1) // 34, "names")

print("\na set of 8-byte keys, 9 bytes per slot:", ", ".join(f"{72 / a:.0f} bits per key at {a:.1%}" for a in (0.875, 0.4768)), "| a Bloom filter with 1 % wrong:", round(-log2(0.01) / 0.693147, 1), "bits")
print("1,088 MiB in pages of 16 KiB:", f"{1088 * 64:,}")
print("Rust 2016: from 60 % to 90 % full, the late entries want the first half, where 40 % are free. n, closed form")
for n in (9832, 19664, 39328, 78656):
    slots = 2**int(log2(n))                    # the new table when it's 60 to 90 % full
    late = int(0.9 * slots) - n // 2
    way = late / 0.6 / 4                       # they want late / 0.6 slots, and place x goes on to 1.5 x: a quarter of that on average
    print(f"  {n:>6,}: {late:,} x {way:,.0f} x 4/3 / {n:,} = {late * way * 4 / 3 / n:,.0f}")

def h(x):                                      # hash() of swiss.h
    x ^= x >> 33; x = x * 0xff51afd7ed558ccd % 2**64; x ^= x >> 33; x = x * 0xc4ceb9fe1a85ec53 % 2**64
    return x ^ x >> 33
print("tags of the guests:", ", ".join(f"{name} {h(k) >> 57:02x}" for name, k in (("Ana", 2483), ("Ben", 9487), ("Cleo", 7483), ("Dan", 1483), ("Eva", 5480))))
