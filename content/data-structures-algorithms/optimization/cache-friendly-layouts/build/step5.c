/* Step 5: a clock instead of a counter. Birthdays of 4,000,000 pupils, smallest of 15 rounds */
#include "desk.h"
#include <time.h>
enum { N = 4000000 };
typedef struct { int32_t v[16]; } Folder;
static volatile int32_t sink;                                /* without it the compiler deletes the loops */
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }

int main(void) {
    Folder *folder = room(N * sizeof *folder);
    int32_t *sheet = room(N * sizeof *sheet);
    for (int i = 0; i < N; i++) folder[i].v[1] = sheet[i] = (i * 211LL + 7) % 365 + 1;
    double f = 1e18, s = 1e18;
    for (int round = 0; round < 15; round++) {               /* they take turns: a slow moment hits both */
        int32_t c = 0; double t = now();
        for (int i = 0; i < N; i++) c += folder[i].v[1] == 100;
        sink = c; t = now() - t; if (t < f) f = t;
        c = 0; t = now();
        for (int i = 0; i < N; i++) c += sheet[i] == 100;
        sink = c; t = now() - t; if (t < s) s = t;
    }
    printf("folders %.2f ns per pupil, sheets %.2f ns: %.0f times faster\n", f / N, s / N, f / s);
}
