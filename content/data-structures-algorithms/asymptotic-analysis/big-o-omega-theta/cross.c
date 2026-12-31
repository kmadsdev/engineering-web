/* Insertion sort against merge sort for small n, and a merge sort that hands short pieces to insertion sort. Built and run by bench.py */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#define TOTAL (1 << 20)
static int32_t source[TOTAL], work[TOTAL], spare[TOTAL];
static int cutoff = 1;

static void insertion(int32_t *a, int n) {
    for (int i = 1; i < n; i++) {
        int32_t x = a[i];
        int j = i;
        while (j > 0 && a[j - 1] > x) { a[j] = a[j - 1]; j--; }
        a[j] = x;
    }
}
static void merge(int32_t *a, int n) {
    if (n <= cutoff) { insertion(a, n); return; }
    int half = n / 2, i = 0, j = half, k = 0;
    merge(a, half);
    merge(a + half, n - half);
    memcpy(spare, a, half * sizeof *a);
    while (i < half && j < n) { if (a[j] < spare[i]) a[k++] = a[j++]; else a[k++] = spare[i++]; }
    while (i < half) a[k++] = spare[i++];
}
static long count_insertion(int32_t *a, int n) {          /* the same algorithms, counting comparisons */
    long c = 0;
    for (int i = 1; i < n; i++) { int32_t x = a[i]; int j = i; while (j > 0) { c++; if (a[j - 1] <= x) break; a[j] = a[j - 1]; j--; } a[j] = x; }
    return c;
}
static long count_merge(int32_t *a, int n) {
    if (n < 2) return 0;
    int half = n / 2, i = 0, j = half, k = 0;
    long c = count_merge(a, half) + count_merge(a + half, n - half);
    memcpy(spare, a, half * sizeof *a);
    while (i < half && j < n) { c++; if (a[j] < spare[i]) a[k++] = a[j++]; else a[k++] = spare[i++]; }
    while (i < half) a[k++] = spare[i++];
    return c;
}
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static double once(void (*sort)(int32_t *, int), int n, int cut) {      /* ns per list, one run */
    int lists = TOTAL / n;
    cutoff = cut;
    memcpy(work, source, sizeof work);
    double start = now();
    for (int k = 0; k < lists; k++) sort(work + (long)k * n, n);
    double spent = (now() - start) / lists;
    for (int k = 0; k < lists; k++) for (int i = 1; i < n; i++) if (work[(long)k * n + i - 1] > work[(long)k * n + i]) { puts("NOT SORTED"); exit(1); }
    return spent;
}
static double min(double a, double b) { return a < b ? a : b; }
int main(void) {
    srandom(41);
    for (int i = 0; i < TOTAL; i++) source[i] = (int32_t)random();
    int last = 0, next = 0;
    int sizes[] = {8, 16, 32, 64, 96, 128, 192, 256, 512};
    printf("%5s %12s %12s %14s %11s %11s\n", "n", "insertion ns", "merge ns", "merge, cut 16", "compares i", "compares m");
    for (unsigned s = 0; s < sizeof sizes / sizeof *sizes; s++) {
        int n = sizes[s], lists = TOTAL / n;
        double i = 1e18, m = 1e18, h = 1e18, ci = 0, cm = 0;
        for (int round = 0; round < 9; round++) {              /* the three take turns, the fastest run of each counts */
            i = min(i, once(insertion, n, 1)); m = min(m, once(merge, n, 1)); h = min(h, once(merge, n, 16));
        }
        memcpy(work, source, sizeof work);
        for (int k = 0; k < lists; k++) ci += count_insertion(work + (long)k * n, n);
        memcpy(work, source, sizeof work);
        for (int k = 0; k < lists; k++) cm += count_merge(work + (long)k * n, n);
        if (m >= i * 4 / 3) last = n;                          /* a smaller gap isn't counted as a win */
        if (i >= m * 4 / 3 && !next) next = n;
        printf("%5d %12.1f %12.1f %14.1f %11.1f %11.1f\n", n, i, m, h, ci / lists, cm / lists);
    }
    printf("clearly faster, by a third or more: insertion sort up to n = %d, merge sort from n = %d on\n", last, next);
    int cuts[] = {1, 8, 16, 32, 64, 128};
    printf("merge sort of 4,096 numbers, short pieces go to insertion sort:\n");
    double best[] = {1e18, 1e18, 1e18, 1e18, 1e18, 1e18};
    for (int round = 0; round < 9; round++) for (int c = 0; c < 6; c++) best[c] = min(best[c], once(merge, 4096, cuts[c]));
    for (int c = 0; c < 6; c++) printf("pieces up to %3d: %6.0f us\n", cuts[c], best[c] / 1e3);
    return 0;
}
