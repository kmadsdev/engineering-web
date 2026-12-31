/* Times for speed.py: remainders, prime tests, sieves. Every result is used, so no loop is optimized away. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef uint64_t u64;
typedef unsigned __int128 u128;
#define P31 1000000007ULL
#define ROUNDS 5

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static u64 opaque(u64 x) { __asm__ volatile("" : "+r"(x)); return x; }

/* each step needs the result of the step before. The fastest round of all passes counts. */
#define PASSES 4
#define TEN(s) s; s; s; s; s; s; s; s; s; s
static double best[32]; static const char *names[32];
#define TIME(k, name, start, step) do { u64 x = 0; names[k] = name; \
    for (int r = 0; r < ROUNDS; r++) { x = opaque(start); double t = now(); \
        for (int i = 0; i < 1000000; i++) { step; } t = (now() - t) / 1000000; if (!best[k] || t < best[k]) best[k] = t; } \
    sink += x; } while (0)
#define KEEP(var, t) do { double v = (t); if (!(var) || v < (var)) var = v; } while (0)

static u64 mont(u64 a, u64 b, u64 n, u64 ni) {            /* a * b / 2^64 mod n, n odd and below 2^63 */
    u128 t = (u128)a * b; u64 m = (u64)t * ni;
    u64 r = (u64)((t + (u128)m * n) >> 64); return r >= n ? r - n : r; }

static u64 mulmod(u64 a, u64 b, u64 n) { return (u128)a * b % n; }
static u64 power(u64 b, u64 e, u64 n) { u64 r = 1; for (; e; e >>= 1) { if (e & 1) r = mulmod(r, b, n); b = mulmod(b, b, n); } return r; }
static int miller(u64 n) {
    static const int bases[12] = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37};
    int s = __builtin_ctzll(n - 1); u64 d = (n - 1) >> s;
    for (int k = 0; k < 12; k++) {
        if (n % bases[k] == 0) return n == (u64)bases[k];
        u64 x = power(bases[k], d, n); int ok = x == 1 || x == n - 1;
        for (int i = 1; i < s && !ok; i++) { x = mulmod(x, x, n); ok = x == n - 1; }
        if (!ok) return 0; }
    return 1; }
static int trial(u64 n) { if (n % 2 == 0) return n == 2; for (u64 q = 3; q <= n / q; q += 2) if (n % q == 0) return 0; return n > 1; }

static u64 sieve_bytes(u64 n) {
    char *no = calloc(n, 1); u64 c = 0;
    for (u64 p = 2; p * p < n; p++) if (!no[p]) for (u64 m = p * p; m < n; m += p) no[m] = 1;
    for (u64 i = 2; i < n; i++) c += !no[i];
    free(no); return c; }
static u64 sieve_blocks(u64 n) {                          /* one bit per odd number, 128 KiB at a time */
    enum { BYTES = 128 * 1024 }; const u64 span = BYTES * 8ULL;
    static uint64_t bits[BYTES / 8]; static u64 prime[4000], next[4000]; int k = 0; u64 c = 1;
    for (u64 q = 3; q * q < n; q += 2) if (trial(q)) { prime[k] = q; next[k++] = (q * q - 1) / 2; }
    for (u64 from = 0; from < n / 2; from += span) {      /* bit i stands for the number 2i + 1 */
        u64 to = from + span < n / 2 ? from + span : n / 2;
        memset(bits, 0, sizeof bits); if (!from) bits[0] = 1;
        for (int j = 0; j < k; j++) { u64 i = next[j]; for (; i < to; i += prime[j]) bits[(i - from) >> 6] |= 1ULL << ((i - from) & 63); next[j] = i; }
        c += to - from; for (u64 i = 0; i < (to - from + 63) / 64; i++) c -= __builtin_popcountll(bits[i]); }
    return c; }

int main(void) {
    u64 sink = 0, n = opaque(P31), wide = opaque(9223372036854775783ULL), mask = opaque(1023), ni = 1;
    for (int i = 0; i < 6; i++) ni *= 2 - wide * ni;
    ni = -ni;
    static const u64 primes[] = {65521, 16777213, 4294967291ULL, 1099511627689ULL, 281474976710597ULL, 72057594037927931ULL, 9223372036854775783ULL};
    double bt[7] = {0}, bm[7] = {0}, bs[3] = {0}, t; u64 count[3];
    for (int pass = 0; pass < PASSES; pass++) {
        TIME(0, "x + 1", 5, TEN(x = opaque(x + 1)));             /* ten additions are ten cycles */
        TIME(1, "x * x + 1; & 1023", 5, x = (x * x + 1) & mask);
        TIME(2, "x * x + 1; % 1000000007 known to the compiler", 5, x = (x * x + 1) % P31);
        TIME(3, "x * x + 1; % n read at run time", 5, x = (x * x + 1) % n);
        TIME(4, "x * x; % n with 63-bit n through 128 bits", 5, x = mulmod(x, x, wide));
        TIME(5, "x * x; Montgomery with the same n", 5, x = mont(x, x, wide, ni));
        for (int i = 0; i < 7; i++) {
            int reps = i < 3 ? 200 : 1;
            if (i < 6 || pass < 2) { t = now(); for (int j = 0; j < reps; j++) sink += trial(opaque(primes[i])); KEEP(bt[i], (now() - t) / reps); }
            for (int r = 0; r < 5; r++) { t = now(); for (int j = 0; j < 100; j++) sink += miller(opaque(primes[i])); KEEP(bm[i], (now() - t) / 100); }
            if (!miller(primes[i])) return 1; }
        t = now(); count[0] = sieve_bytes(100000000); KEEP(bs[0], now() - t);
        t = now(); count[1] = sieve_blocks(100000000); KEEP(bs[1], now() - t);
        if (pass < 2) { t = now(); count[2] = sieve_blocks(1000000000); KEEP(bs[2], now() - t); } }
    best[0] /= 10;
    for (int k = 0; k < 6; k++) printf("%s,%.2f\n", names[k], best[k]);
    for (int i = 0; i < 7; i++) printf("prime %llu,%.0f,%.0f\n", primes[i], bt[i], bm[i]);
    const char *what[3] = {"bytes 100000000", "blocks 100000000", "blocks 1000000000"};
    for (int i = 0; i < 3; i++) printf("sieve %s,%llu,%.0f\n", what[i], count[i], bs[i] / 1e6);
    return sink == 42; }
