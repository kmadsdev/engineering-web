/* What does an open cost if every author's newest posts lie in memory? One core, the fastest of 7 rounds.
   cc -O2 merge.c -o merge && ./merge        needs 1.5 GB of memory */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <time.h>
#define AUTHORS 5000000u
#define KEEP 16                                 /* newest 16 numbers of each author: 128 bytes, one cache line of this machine */
static uint64_t s = 88172645463325252ull;
static uint64_t rnd(void) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; }
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec / 1e9; }

int main(void) {
    uint64_t (*door)[KEEP] = aligned_alloc(128, (size_t)AUTHORS * 128), (*box)[20] = malloc((size_t)AUTHORS * 160);
    for (uint32_t a = 0; a < AUTHORS; a++) {    /* two posts a day for eight days, newest first */
        uint64_t t = 0;
        for (int i = 0; i < KEEP; i++) { t += rnd() % 86400000; door[a][i] = ((uint64_t)1 << 40) - t; }
        for (int i = 0; i < 20; i++) box[a][i] = door[a][0] - i;
    }
    int sizes[] = {1, 10, 30, 100, 300, 1000, 3000}; uint64_t sum = 0; double best[7];
    enum { WANT = 1 << 22 }; uint32_t *who = malloc(WANT * 4);
    for (int i = 0; i < WANT; i++) who[i] = rnd() % AUTHORS;
    double t0 = now(); for (int i = 0; i < 1000000; i++) for (int j = 0; j < 20; j++) sum += box[who[i]][j];
    printf("one prepared list of 20: %6.3f us\n", (now() - t0));
    printf("lists merged   us per open   opens/s on one core\n");
    for (int round = 0; round < 7; round++) for (int k = 0; k < 7; k++) {
        int n = sizes[k], opens = WANT / n; if (opens > 200000) opens = 200000;
        t0 = now();
        for (int o = 0; o < opens; o++) {
            uint64_t top[20] = {0};             /* the 20 newest so far, newest first */
            for (int i = 0; i < n; i++) {
                uint64_t *d = door[who[(size_t)o * n + i]];
                for (int j = 0; j < KEEP && d[j] > top[19]; j++) {     /* older than the 20th: the rest of this list is too */
                    int p = 19; while (p > 0 && top[p - 1] < d[j]) { top[p] = top[p - 1]; p--; }
                    top[p] = d[j];
                }
            }
            sum += top[19];
        }
        double us = (now() - t0) / opens * 1e6; if (round == 0 || us < best[k]) best[k] = us;
    }
    for (int k = 0; k < 7; k++) printf("%12d %13.2f %21.0f\n", sizes[k], best[k], 1e6 / best[k]);
    return sum == 42;
}
