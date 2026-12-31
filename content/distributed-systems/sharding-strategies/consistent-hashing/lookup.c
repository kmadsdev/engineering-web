// Time of one lookup: modulo, jump hash, and a binary search in rings of three sizes.
// cc -O2 -o lookup lookup.c && ./lookup
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
typedef struct { uint32_t place, server; } Point;           // 8 bytes, 32-bit circle as in ketama
static uint64_t mix(uint64_t z) { z += 0x9E3779B97F4A7C15ull; z = (z ^ z >> 30) * 0xBF58476D1CE4E5B9ull; z = (z ^ z >> 27) * 0x94D049BB133111EBull; return z ^ z >> 31; }
static int cmp(const void *a, const void *b) { uint32_t x = ((Point *)a)->place, y = ((Point *)b)->place; return (x > y) - (x < y); }
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static int jump(uint64_t key, int n) { int64_t b = -1, j = 0; while (j < n) { b = j; key = key * 2862933555777941757ull + 1; j = (b + 1) * ((double)(1ll << 31) / (double)((key >> 33) + 1)); } return (int)b; }
static uint32_t find(const Point *p, uint32_t n, uint32_t h) {      // first place >= h, else the first point
    uint32_t lo = 0, hi = n;
    while (lo < hi) { uint32_t mid = (lo + hi) / 2; if (p[mid].place < h) lo = mid + 1; else hi = mid; }
    return p[lo == n ? 0 : lo].server;
}
int main(void) {
    enum { N = 5000000 };
    int sizes[] = {5, 100, 1000};
    printf("servers   points   ring KB   modulo ns   jump ns   ring ns\n");
    for (int s = 0; s < 3; s++) {
        uint32_t servers = sizes[s], n = servers * 160;
        Point *p = malloc(n * sizeof *p);
        for (uint32_t i = 0; i < n; i++) p[i] = (Point){(uint32_t)mix(i + 1), i / 160};
        qsort(p, n, sizeof *p, cmp);
        double best[3] = {1e9, 1e9, 1e9};
        uint64_t x = 1;                                      // each lookup needs the result of the one before
        for (int round = 0; round < 5; round++) {
            double t = now(); for (int i = 0; i < N; i++) x = mix(x + i) % servers + x % 7;                t = (now() - t) / N; if (t < best[0]) best[0] = t;
            t = now(); for (int i = 0; i < N; i++) x = jump(mix(x + i), servers);                          t = (now() - t) / N; if (t < best[1]) best[1] = t;
            t = now(); for (int i = 0; i < N; i++) x = find(p, n, (uint32_t)mix(x + i));                   t = (now() - t) / N; if (t < best[2]) best[2] = t;
        }
        printf("%7u %8u %9.1f %11.1f %9.1f %9.1f\n", servers, n, n * 8 / 1000.0, best[0], best[1], best[2]);
        if (x == 42) puts("");
        free(p);
    }
}
