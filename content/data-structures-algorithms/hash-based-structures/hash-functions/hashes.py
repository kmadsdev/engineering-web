# The hash functions of this page, each checked against published values. Run: python3 hashes.py
import os, sys, zlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from fnv import fnv1a, finish
M = 2**64 - 1
PHI = 0x9E3779B97F4A7C15                                             # 2**64 / 1.618..., odd
r8 = lambda p, i: int.from_bytes(p[i:i+8], "little")
r4 = lambda p, i: int.from_bytes(p[i:i+4], "little")
le = lambda x: x.to_bytes(8, "little")

SECRET = (0xa0761d6478bd642f, 0xe7037ed1a0b428db, 0x8ebc6af09c88c6e3, 0x589965cc75374cc3)
def wyhash(p, seed=0, s=SECRET, condom=1):                           # wyhash_final4, WYHASH_CONDOM 1 or 2
    def mum(a, b):                                                   # 64 x 64 bits = 128 bits, in two halves
        r = a * b; lo, hi = r & M, r >> 64
        return (lo, hi) if condom == 1 else (a ^ lo, b ^ hi)
    def mix(a, b): x, y = mum(a, b); return x ^ y
    n = len(p); seed ^= mix(seed ^ s[0], s[1])
    if n <= 16:
        if n >= 4: k = (n >> 3) << 2; a = r4(p, 0) << 32 | r4(p, k); b = r4(p, n-4) << 32 | r4(p, n-4-k)
        elif n > 0: a = p[0] << 16 | p[n >> 1] << 8 | p[n-1]; b = 0
        else: a = b = 0
    else:
        i, q = n, 0
        if i > 48:
            s1 = s2 = seed
            while True:
                seed = mix(r8(p, q) ^ s[1], r8(p, q+8) ^ seed); s1 = mix(r8(p, q+16) ^ s[2], r8(p, q+24) ^ s1)
                s2 = mix(r8(p, q+32) ^ s[3], r8(p, q+40) ^ s2); q += 48; i -= 48
                if i <= 48: break
            seed ^= s1 ^ s2
        while i > 16: seed = mix(r8(p, q) ^ s[1], r8(p, q+8) ^ seed); i -= 16; q += 16
        a, b = r8(p, q+i-16), r8(p, q+i-8)
    a, b = mum(a ^ s[1], b ^ seed)
    return mix(a ^ s[0] ^ n, b ^ s[1])

rot = lambda x, k: (x << k | x >> (64 - k)) & M
def siphash(p, key, c=1, d=3):                                       # c rounds for each 8 bytes, d at the end
    k0, k1 = r8(key, 0), r8(key, 8)
    v0, v1, v2, v3 = k0 ^ 0x736f6d6570736575, k1 ^ 0x646f72616e646f6d, k0 ^ 0x6c7967656e657261, k1 ^ 0x7465646279746573
    def rounds(n):
        nonlocal v0, v1, v2, v3
        for _ in range(n):
            v0 = (v0 + v1) & M; v1 = rot(v1, 13) ^ v0; v0 = rot(v0, 32); v2 = (v2 + v3) & M; v3 = rot(v3, 16) ^ v2
            v0 = (v0 + v3) & M; v3 = rot(v3, 21) ^ v0; v2 = (v2 + v1) & M; v1 = rot(v1, 17) ^ v2; v2 = rot(v2, 32)
    n = len(p); q = p + bytes(7 - n % 8) + bytes([n & 255])
    for i in range(0, len(q), 8): m = r8(q, i); v3 ^= m; rounds(c); v0 ^= m
    v2 ^= 255; rounds(d); return v0 ^ v1 ^ v2 ^ v3

def java(text):                                                      # String.hashCode, the 32 bits without a sign
    h = 0
    for unit in memoryview(text.encode("utf-16-le")).cast("H"): h = (31 * h + unit) & 0xffffffff
    return h
def crc32(data):                                                     # as in gzip, PNG and Ethernet, bit by bit
    r = 0xffffffff
    for byte in data:
        r ^= byte
        for _ in range(8): r = r >> 1 ^ (0xedb88320 if r & 1 else 0)
    return r ^ 0xffffffff

KEY = bytes(range(16))
msgs = [b"", b"a", b"abc", b"message digest", b"abcdefghijklmnopqrstuvwxyz", b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789", b"1234567890" * 8]
want = [0x0409638ee2bde459, 0xa8412d091b5fe0a9, 0x32dd92e4b2915153, 0x8619124089a3a16b, 0x7a43afb61d7f5f40, 0xff42329b90e50d58, 0xc39cab13b115aad3]
assert [wyhash(m, i) for i, m in enumerate(msgs)] == want            # Zig 0.15.1, lib/std/hash/wyhash.zig
assert siphash(KEY[:15], KEY, 2, 4) == 0xa129ca6149be45e5            # the paper, appendix A
assert crc32(b"123456789") == 0xcbf43926 == zlib.crc32(b"123456789")
assert java("Aa") == java("BB") == 2112

if __name__ == "__main__":
    print("all published values match")
    for name in ("Anna", "Anne"):
        d = name.encode()
        print(f"{name}  java {java(name):08x}  crc32 {crc32(d):08x}  fnv1a {fnv1a(d):016x}  wyhash {wyhash(d):016x}  siphash-1-3 {siphash(d, KEY):016x}")
