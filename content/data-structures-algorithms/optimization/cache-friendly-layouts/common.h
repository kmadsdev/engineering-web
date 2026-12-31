/* What every measuring program here needs: a clock, a place for answers, and a way to empty the caches. */
#include <mach/mach_time.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>

static volatile int64_t sink;              /* every answer goes here, or the compiler deletes the loop */
#define SCALAR _Pragma("clang loop vectorize(disable) interleave(disable) unroll(disable)")

static double now(void) {                  /* nanoseconds */
    static mach_timebase_info_data_t t;
    if (!t.denom) mach_timebase_info(&t);
    return (double)mach_absolute_time() * t.numer / t.denom;
}
static void *room(size_t bytes) {          /* fresh memory that starts at a page */
    void *p = mmap(0, bytes, PROT_READ | PROT_WRITE, MAP_ANON | MAP_PRIVATE, -1, 0);
    if (p == MAP_FAILED) { puts("no memory"); exit(1); }
    memset(p, 1, bytes);
    return p;
}
static void empty_desk(void) {             /* read 128 MiB of something else: nothing of ours stays in a cache */
    static int64_t *other;
    size_t n = (128u << 20) / 8;
    if (!other) other = room(n * 8);
    int64_t s = 0;
    for (size_t i = 0; i < n; i++) s += other[i];
    sink = s;
}
static uint32_t dice(void) {               /* the same "random" numbers in each run */
    static uint64_t x = 88172645463325252ull;
    x ^= x << 13; x ^= x >> 7; x ^= x << 17;
    return (uint32_t)(x >> 32);
}
static uint32_t *shuffled(uint32_t n) {
    uint32_t *p = malloc(n * sizeof *p);
    for (uint32_t i = 0; i < n; i++) p[i] = i;
    for (uint32_t i = n - 1; i > 0; i--) { uint32_t j = dice() % (i + 1), t = p[i]; p[i] = p[j]; p[j] = t; }
    return p;
}
static void keep(double *best, double t) { if (*best == 0 || t < *best) *best = t; }
static double clock_ghz(void) {            /* a chain of additions: one per cycle */
    double best = 0;
    for (int r = 0; r < 9; r++) {
        uint64_t x = r, n = 2000000; double t = now();
        for (uint64_t i = 0; i < n; i++) __asm__ volatile("add %0, %0, #1" : "+r"(x));
        keep(&best, (now() - t) / n); sink = (int64_t)x;
    }
    return 1 / best;
}
