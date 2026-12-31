/* Why the strip is slower than one plain loop over the same targets: 16,000,000 targets in 1,000,000 rows, added up four times.
   Only the lengths of the rows or their order differ. The four take turns, the fastest round of each counts. Started by measure.py rows */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define N 1000000u
#define M 16000000u
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static int shorter(const void *a, const void *b) { uint32_t x = *(const uint32_t *)a, y = *(const uint32_t *)b; return (x > y) - (x < y); }
static uint32_t *totals(const uint32_t *length) {
    uint32_t *off = malloc(4ull * (N + 1)); off[0] = 0;
    for (uint32_t u = 0; u < N; u++) off[u + 1] = off[u] + length[u];
    return off;
}
int main(void) {
    uint32_t *tgt = malloc(4ull * M), *length = calloc(N, 4), *same = malloc(4ull * N); uint64_t rng = 88172645463325252ull;
    for (uint32_t e = 0; e < M; e++) {
        rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17;
        tgt[e] = (uint32_t)rng % N; length[(rng >> 32) % N]++;
    }
    for (uint32_t u = 0; u < N; u++) same[u] = M / N;
    uint32_t one[2] = {0, M}, *off[4] = {one, totals(same), NULL, totals(length)}, rows[4] = {1, N, N, N};
    qsort(length, N, 4, shorter); off[2] = totals(length);
    const char *name[] = {"one loop over all targets", "all rows 16 long", "random lengths, sorted", "random lengths, as they come"};
    double best[4] = {1e18, 1e18, 1e18, 1e18}; uint64_t right = 0;
    for (int round = 0; round < 15; round++) for (int k = 0; k < 4; k++) {
        uint64_t s = 0; double t = now();
        for (uint32_t u = 0; u < rows[k]; u++) for (uint32_t i = off[k][u], e = off[k][u + 1]; i < e; i++) s += tgt[i];
        t = (now() - t) / M; if (t < best[k]) best[k] = t;
        if (!right) right = s;
        if (s != right) { printf("another sum\n"); return 1; }
    }
    printf("%-30s%11s\n", "rows", "per edge");
    for (int k = 0; k < 4; k++) printf("%-30s%8.2f ns\n", name[k], best[k]);
    printf("one row of 16 adds %.1f ns\n", (best[1] - best[0]) * M / N);
    return 0;
}
