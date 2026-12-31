// Ones in a bitmap, and three bitmaps combined. Compiled and started by bench.py
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
typedef uint64_t u64;
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
__attribute__((noinline)) static u64 one(const u64 *a, size_t n) {   // one word per turn
    u64 c = 0;
    #pragma clang loop vectorize(disable) interleave(disable) unroll(disable)
    for (size_t i = 0; i < n; i++) c += __builtin_popcountll(a[i]);
    return c; }
__attribute__((noinline)) static u64 many(const u64 *a, size_t n) {  // the same source, vectorized
    u64 c = 0; for (size_t i = 0; i < n; i++) c += __builtin_popcountll(a[i]); return c; }
__attribute__((noinline)) static void and2(u64 *t, const u64 *a, const u64 *b, size_t n) { for (size_t i = 0; i < n; i++) t[i] = a[i] & b[i]; }
__attribute__((noinline)) static void not2(u64 *t, const u64 *c, size_t n) { for (size_t i = 0; i < n; i++) t[i] &= ~c[i]; }
static u64 filter(u64 *t, const u64 *a, const u64 *b, const u64 *c, size_t n, size_t block) {
    u64 r = 0;                                      // block == n: each step runs over the whole bitmap
    for (size_t i = 0; i < n; i += block) {
        size_t m = n - i < block ? n - i : block; u64 *s = block == n ? t + i : t;
        and2(s, a + i, b + i, m); not2(s, c + i, m); r += many(s, m); }
    return r; }
__attribute__((noinline)) static u64 pass(const u64 *a, const u64 *b, const u64 *c, size_t n) {   // one loop, no result stored
    u64 r = 0; for (size_t i = 0; i < n; i++) r += __builtin_popcountll(a[i] & b[i] & ~c[i]); return r; }
#define TIME(call, out) do { double best = 1e9; long reps = 1 + 40000000 / (long)(m * 24); for (int k = 0; k < 9; k++) { \
    double s = now(); for (long j = 0; j < reps; j++) { call; __asm__ volatile("" :: "r"(p), "r"(t) : "memory"); } \
    double d = (now() - s) / reps; if (d < best) best = d; } out = m * 24.0 / best / 1e9; } while (0)
#define BEST(what, bytes, reps, call) do { double b = 1e9; u64 r = 0; for (int k = 0; k < 15; k++) { \
    double s = now(); for (long j = 0; j < (reps); j++) { r = call; __asm__ volatile("" :: "r"(p), "r"(t) : "memory"); } \
    double d = (now() - s) / (reps); if (d < b) b = d; } \
    printf("%-28s %9.4f ms %6.1f GB/s  %llu ones\n", what, b * 1e3, (bytes) / b / 1e9, r); } while (0)
int main(void) {
    size_t big = 125000064, small = 4096, n = 15625000;             // words: 1 GB, 32 KiB, 125 MB
    u64 *p = malloc(big * 8), *t = malloc(n * 8), x = 180;
    for (size_t i = 0; i < big; i++) { x ^= x << 13; x ^= x >> 7; x ^= x << 17; p[i] = x; }
    memset(t, 1, n * 8);
    BEST("one word, 32 KiB", small * 8.0, 20000, one(p, small));
    BEST("one word, 1 GB", big * 8.0, 1, one(p, big));
    BEST("vectorized, 32 KiB", small * 8.0, 20000, many(p, small));
    BEST("vectorized, 1 GB", big * 8.0, 1, many(p, big));
    BEST("filter, whole bitmaps", n * 24.0, 1, filter(t, p, p + n, p + 2 * n, n, n));
    BEST("filter, blocks of 32 KiB", n * 24.0, 1, filter(t, p, p + n, p + 2 * n, n, small));
    BEST("filter, one pass", n * 24.0, 1, pass(p, p + n, p + 2 * n, n));
    printf("KiB per bitmap, GB/s of input: whole bitmaps, blocks, one pass\n");
    size_t kib[] = {4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768, 65536, 122070};
    for (int i = 0; i < 16; i++) {
        size_t m = kib[i] * 128, off = m + 1024 < n ? m + 1024 : m; double w, b, o;
        const u64 *x = p, *y = p + off, *z = p + 2 * off;
        TIME(filter(t, x, y, z, m, m), w); TIME(filter(t, x, y, z, m, m < small ? m / 2 : small), b); TIME(pass(x, y, z, m), o);
        printf("%6zu %6.1f %6.1f %6.1f\n", kib[i], w, b, o); } }
