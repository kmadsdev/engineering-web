// Time of one hash by length of the key, each key found through the hash before it. Compiled and run by speed.py
#include <CommonCrypto/CommonDigest.h>
#include <arm_acle.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <time.h>
#define R(x, k) ((x) << (k) | (x) >> (64 - (k)))
typedef uint64_t u64;
typedef const uint8_t *P;
static inline u64 r8(P p) { u64 v; memcpy(&v, p, 8); return v; }
static inline u64 r4(P p) { uint32_t v; memcpy(&v, p, 4); return v; }
static u64 fnv(P p, size_t n) { u64 h = 0xcbf29ce484222325; while (n--) h = (h ^ *p++) * 0x100000001b3; return h; }
static u64 times31(P p, size_t n) { uint32_t h = 0; while (n--) h = 31 * h + *p++; return h; }
static inline u64 mix(u64 a, u64 b) { __uint128_t r = (__uint128_t)a * b; return (u64)r ^ (u64)(r >> 64); }
static const u64 s[4] = { 0xa0761d6478bd642f, 0xe7037ed1a0b428db, 0x8ebc6af09c88c6e3, 0x589965cc75374cc3 };
static u64 wy(P p, size_t n) {
    u64 seed = mix(s[0], s[1]), a, b; size_t i = n;
    if (n <= 16) {
        if (n >= 4) { size_t k = n >> 3 << 2; a = r4(p) << 32 | r4(p + k); b = r4(p + n - 4) << 32 | r4(p + n - 4 - k); }
        else if (n) { a = (u64)p[0] << 16 | (u64)p[n >> 1] << 8 | p[n - 1]; b = 0; } else a = b = 0;
    } else {
        if (i > 48) {
            u64 x = seed, y = seed;
            do { seed = mix(r8(p) ^ s[1], r8(p + 8) ^ seed); x = mix(r8(p + 16) ^ s[2], r8(p + 24) ^ x); y = mix(r8(p + 32) ^ s[3], r8(p + 40) ^ y); p += 48; i -= 48; } while (i > 48);
            seed ^= x ^ y;
        }
        for (; i > 16; i -= 16, p += 16) seed = mix(r8(p) ^ s[1], r8(p + 8) ^ seed);
        a = r8(p + i - 16); b = r8(p + i - 8);
    }
    __uint128_t r = (__uint128_t)(a ^ s[1]) * (b ^ seed);
    return mix((u64)r ^ s[0] ^ n, (u64)(r >> 64) ^ s[1]);
}
#define ROUND v0 += v1; v1 = R(v1, 13) ^ v0; v0 = R(v0, 32); v2 += v3; v3 = R(v3, 16) ^ v2; v0 += v3; v3 = R(v3, 21) ^ v0; v2 += v1; v1 = R(v1, 17) ^ v2; v2 = R(v2, 32);
static inline __attribute__((always_inline)) u64 sip(P p, size_t n, int c, int d) {
    u64 k0 = 0x0706050403020100, k1 = 0x0f0e0d0c0b0a0908, m, last = (u64)n << 56;
    u64 v0 = k0 ^ 0x736f6d6570736575, v1 = k1 ^ 0x646f72616e646f6d, v2 = k0 ^ 0x6c7967656e657261, v3 = k1 ^ 0x7465646279746573;
    size_t i = 0;
    for (; i + 8 <= n; i += 8) { m = r8(p + i); v3 ^= m; for (int j = 0; j < c; j++) { ROUND } v0 ^= m; }
    for (size_t j = 0; i + j < n; j++) last |= (u64)p[i + j] << 8 * j;
    v3 ^= last; for (int j = 0; j < c; j++) { ROUND } v0 ^= last;
    v2 ^= 255; for (int j = 0; j < d; j++) { ROUND }
    return v0 ^ v1 ^ v2 ^ v3;
}
static u64 sip13(P p, size_t n) { return sip(p, n, 1, 3); }
static u64 sip24(P p, size_t n) { return sip(p, n, 2, 4); }
static u64 crc(P p, size_t n) {                              // CRC-32, the processor's own instruction
    uint32_t r = ~0u; for (; n >= 8; n -= 8, p += 8) r = __crc32d(r, r8(p));
    while (n--) r = __crc32b(r, *p++);
    return ~r;
}
static u64 sha(P p, size_t n) { uint8_t d[32]; CC_SHA256(p, (CC_LONG)n, d); return r8(d); }
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static uint8_t buf[70000];
int main(void) {
    struct { const char *name; u64 (*f)(P, size_t); } F[] = { {"crc32", crc}, {"wyhash", wy}, {"times31", times31}, {"fnv1a", fnv}, {"siphash13", sip13}, {"siphash24", sip24}, {"sha256", sha} };
    size_t L[] = { 4, 8, 16, 32, 64, 256, 1024, 4096, 65536 };
    for (int i = 0; i < 70000; i++) buf[i] = (uint8_t)(i * 2654435761u >> 24);
    uint8_t v[15]; for (int i = 0; i < 15; i++) v[i] = i;
    printf("check %llx %llx %llx %llx\n", sip24(v, 15), crc((P)"123456789", 9), fnv((P)"a", 1), wy((P)"", 0));
    printf("ns per key"); for (int l = 0; l < 9; l++) printf("%9zu", L[l]); printf("\n");
    static double best[7][9]; for (int f = 0; f < 7; f++) for (int l = 0; l < 9; l++) best[f][l] = 1e18;
    u64 h = 1;
    for (int round = 0; round < 25; round++) for (int f = 0; f < 7; f++) for (int l = 0; l < 9; l++) {   // the variants take turns
        long n = 3000000 / (L[l] + 60) + 10; double t = now();
        for (long i = 0; i < n; i++) h = F[f].f(buf + (h & 1) * 8, L[l]);      // the next key depends on this hash
        t = (now() - t) / n; if (t < best[f][l]) best[f][l] = t;
    }
    for (int f = 0; f < 7; f++) { printf("%-10s", F[f].name); for (int l = 0; l < 9; l++) printf("%9.1f", best[f][l]); printf("%9.1f GB/s\n", 65536 / best[f][8]); }
    return h == 0;
}
