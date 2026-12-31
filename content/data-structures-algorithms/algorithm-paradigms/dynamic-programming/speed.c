// Time for one cell. Started by speed.py. Every pair of variants has to give the same answer.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define N 100
#define W 10000
#define L 1000
#define A 1000000
#define ROUNDS 60
static int kilos[N], worth[N], table[N + 1][W + 1], r1[A + 2], r2[W + 1];
static char a[L + 1], b[L + 1], back[L + 1];
static uint8_t can[W + 1];
static uint64_t bits[W / 64 + 2];
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }

static int bag_table(void) {
    for (int i = 0; i < N; i++)
        for (int c = 0; c <= W; c++) {
            int leave = table[i][c], take = c >= kilos[i] ? table[i][c - kilos[i]] + worth[i] : 0;
            table[i + 1][c] = take > leave ? take : leave;
        }
    return table[N][W];
}
#define ONE_ROW(NAME, PRAGMA)                                               \
static int NAME(void) {                                 /* overwritten from the right */ \
    memset(r1, 0, sizeof(int) * (W + 1));                                   \
    for (int i = 0; i < N; i++) {                                           \
        int k = kilos[i], w = worth[i];                                     \
        PRAGMA                                                              \
        for (int c = W; c >= k; c--) {                                      \
            int leave = r1[c], take = r1[c - k] + w;                        \
            r1[c] = take > leave ? take : leave;                            \
        }                                                                   \
    }                                                                       \
    return r1[W];                                                           \
}
ONE_ROW(bag_row, )
ONE_ROW(bag_row_told, _Pragma("clang loop vectorize(assume_safety)"))
#define TWO_ROWS(NAME, PRAGMA)                                              \
static int NAME(void) {                                                     \
    memset(r1, 0, sizeof(int) * (W + 1));                                   \
    int *restrict old = r1, *restrict new = r2;                             \
    for (int i = 0; i < N; i++) {                                           \
        int k = kilos[i], w = worth[i];                                     \
        memcpy(new, old, sizeof(int) * k);                                  \
        PRAGMA                                                              \
        for (int c = k; c <= W; c++) {                                      \
            int leave = old[c], take = old[c - k] + w;                      \
            new[c] = take > leave ? take : leave;                           \
        }                                                                   \
        int *t = old; old = new; new = t;                                   \
    }                                                                       \
    return old[W];                                                          \
}
TWO_ROWS(two_rows, )
TWO_ROWS(two_rows_single, _Pragma("clang loop vectorize(disable) interleave(disable)"))
static int strip_of(int c1, int c2, int c3) {           // three coins, the smallest first
    r1[0] = 0;
    for (int c = 1; c < c3; c++) {
        int best = c >= c1 ? r1[c - c1] : 1 << 29;
        if (c >= c2 && r1[c - c2] < best) best = r1[c - c2];
        r1[c] = best + 1;
    }
    _Pragma("clang loop vectorize(disable) interleave(disable) unroll(disable)")
    for (int c = c3; c <= A; c++) {
        int best = r1[c - c1], y = r1[c - c2], z = r1[c - c3];
        best = y < best ? y : best;
        r1[c] = (z < best ? z : best) + 1;
    }
    return r1[A];
}
static volatile int coin[3] = {1, 4, 6};
static int strip(void) { return strip_of(coin[0], coin[1], coin[2]); }
static int strip_far(void) { return strip_of(coin[0] * 1000, coin[1] * 1000, coin[2] * 1000); }
static int words_rows(void) {
    static int row[L + 1];
    for (int j = 0; j <= L; j++) row[j] = j;
    for (int i = 1; i <= L; i++) {
        int corner = row[0];
        row[0] = i;
        for (int j = 1; j <= L; j++) {
            int up = row[j], best = corner + (a[i - 1] != b[j - 1]);
            if (up + 1 < best) best = up + 1;
            if (row[j - 1] + 1 < best) best = row[j - 1] + 1;
            corner = up, row[j] = best;
        }
    }
    return row[L];
}
#define DIAGONALS(NAME, PRAGMA)                                             \
static int NAME(void) {                                                     \
    static int s[3][L + 1];                                                 \
    int *restrict d0 = s[0], *restrict d1 = s[1], *restrict d2 = s[2];      \
    d0[0] = 0, d1[0] = 1, d1[1] = 1;                                        \
    for (int d = 2; d <= 2 * L; d++) {              /* cells with i + j = d, place i */ \
        int lo = d > L ? d - L : 1, hi = d > L ? L : d - 1;                 \
        if (d <= L) d2[0] = d, d2[d] = d;                                   \
        const char *y = back + L - d;               /* y[i] is b[d - i - 1] */ \
        PRAGMA                                                              \
        for (int i = lo; i <= hi; i++) {                                    \
            int best = d0[i - 1] + (a[i - 1] != y[i]);                      \
            int up = d1[i - 1] + 1, left = d1[i] + 1;                       \
            best = up < best ? up : best;                                   \
            d2[i] = left < best ? left : best;                              \
        }                                                                   \
        int *t = d0; d0 = d1; d1 = d2; d2 = t;                              \
    }                                                                       \
    return d1[L];                                                           \
}
DIAGONALS(diagonals, )
DIAGONALS(diagonals_single, _Pragma("clang loop vectorize(disable) interleave(disable)"))
static int sums_bytes(void) {                           // which total weights can be made?
    memset(can, 0, W + 1), can[0] = 1;
    for (int i = 0; i < N; i++)
        for (int c = W; c >= kilos[i]; c--) can[c] |= can[c - kilos[i]];
    int n = 0;
    for (int c = 0; c <= W; c++) n += can[c];
    return n;
}
static int sums_bits(void) {
    int words = W / 64 + 1, n = 0;
    memset(bits, 0, sizeof bits), bits[0] = 1;
    for (int i = 0; i < N; i++) {
        int far = kilos[i] / 64, by = kilos[i] % 64;
        for (int k = words - 1; k >= far; k--) {
            uint64_t x = bits[k - far] << by;
            if (by && k > far) x |= bits[k - far - 1] >> (64 - by);
            bits[k] |= x;
        }
    }
    for (int c = 0; c <= W; c++) n += bits[c / 64] >> (c % 64) & 1;
    return n;
}
int main(void) {
    uint32_t x = 44;
    for (int i = 0; i < N; i++) {
        x = x * 1664525 + 1013904223, kilos[i] = 1 + (x >> 8) % 400;
        x = x * 1664525 + 1013904223, worth[i] = 1 + (x >> 8) % 1000;
    }
    for (int i = 0; i < L; i++) {
        x = x * 1664525 + 1013904223, a[i] = "ACGT"[(x >> 20) & 3];
        x = x * 1664525 + 1013904223, b[i] = (x >> 10) % 10 ? a[i] : "ACGT"[(x >> 20) & 3];
    }
    for (int i = 0; i < L; i++) back[i] = b[L - 1 - i];
    struct { const char *name; int (*run)(void); double cells; int same; } job[] = {
        {"bag: whole table", bag_table, 1.0 * N * W, 0}, {"bag: one row, from the right", bag_row, 1.0 * N * W, 0},
        {"bag: one row, compiler told", bag_row_told, 1.0 * N * W, 0},
        {"bag: two rows", two_rows, 1.0 * N * W, 0}, {"bag: two rows, cell by cell", two_rows_single, 1.0 * N * W, 0},
        {"coins 1, 4, 6", strip, A, 5}, {"coins 1000, 4000, 6000", strip_far, A, 6},
        {"words: row by row", words_rows, 1.0 * L * L, 7}, {"words: diagonals", diagonals, 1.0 * L * L, 7},
        {"words: diagonals, cell by cell", diagonals_single, 1.0 * L * L, 7},
        {"sums: a byte per cell", sums_bytes, 1.0 * N * W, 10}, {"sums: a bit per cell", sums_bits, 1.0 * N * W, 10}};
    int n = sizeof job / sizeof *job, answer[16];
    double best[16];
    for (int i = 0; i < n; i++) best[i] = 1e18;
    for (int round = 0; round < ROUNDS; round++)
        for (int i = 0; i < n; i++) {
            double t = now();
            answer[i] = job[i].run();
            t = now() - t;
            if (t < best[i]) best[i] = t;
        }
    for (int i = 0; i < n; i++) {
        if (answer[i] != answer[job[i].same]) { printf("%s: another answer\n", job[i].name); return 1; }
        printf("%-31s %8.3f ns per cell %9.3f ms in all\n", job[i].name, best[i] / job[i].cells, best[i] / 1e6);
    }
}
