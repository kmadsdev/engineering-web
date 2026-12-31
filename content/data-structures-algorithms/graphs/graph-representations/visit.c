/* What a visit to each neighbor costs, by the number of vertices. 16,000,000 targets, one number of 4 bytes per vertex.
   xcrun --sdk macosx cc -O2 -o visit visit.c && ./visit */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define M 16000000u
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
int main(void) {
    uint32_t *tgt = malloc(4ull * M); uint64_t rng = 88172645463325252ull; double sink = 0;
    printf("%11s %9s %10s %10s %12s\n", "vertices", "numbers", "read only", "visit", "wait for it");
    for (int bit = 12; bit <= 26; bit += 2) {
        uint32_t n = 1u << bit, *value = malloc(4ull * n);
        for (uint32_t v = 0; v < n; v++) value[v] = 0;                  /* all 0, so that the third loop can use them as part of an address */
        for (uint32_t e = 0; e < M; e++) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; tgt[e] = (uint32_t)(rng >> 32) & (n - 1); }
        double best[3] = {1e18, 1e18, 1e18};
        for (int round = 0; round < 5; round++) {
            uint32_t *p = tgt; __asm__ volatile("" : "+r"(p) : : "memory");
            __asm__ volatile("" : "+r"(value) : : "memory");            /* hides from the compiler that every value is 0 */
            uint32_t s = 0; double t = now();
            for (uint32_t e = 0; e < M; e++) s += p[e];                 /* 1: read the strip, visit nobody */
            t = (now() - t) / M; if (t < best[0]) best[0] = t;
            __asm__ volatile("" : "+r"(p) : : "memory");
            t = now(); for (uint32_t e = 0; e < M; e++) s += value[p[e]];   /* 2: visit each neighbor, the visits overlap */
            t = (now() - t) / M; if (t < best[1]) best[1] = t;
            uint32_t some = M / 4, x = 0;
            t = now(); for (uint32_t e = 0; e < some; e++) x = value[p[e] ^ x];     /* 3: each visit waits for the one before */
            t = (now() - t) / some; if (t < best[2]) best[2] = t;
            sink += s + x;
        }
        char size[16]; if (n >= 1u << 18) snprintf(size, 16, "%u MiB", n >> 18); else snprintf(size, 16, "%u KiB", n >> 8);
        printf("%11u %9s %7.2f ns %7.2f ns %9.2f ns\n", n, size, best[0], best[1], best[2]);
        if (bit == 26) printf("largest graph: a visit that waits takes %.0f times as long as one that doesn't\n", best[2] / best[1]);
        free(value);
    }
    fprintf(stderr, "%f\n", sink);
    return 0;
}
