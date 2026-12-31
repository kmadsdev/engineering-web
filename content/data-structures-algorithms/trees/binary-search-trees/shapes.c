// How deep search trees get, by the order in which the keys arrive. cc -O2 shapes.c -lm -o shapes && ./shapes
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
static uint64_t s = 20; static uint64_t dice(uint64_t n) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return (s >> 11) % n; }
static int *left, *right, *key; static long long total; static int most;
static void swap(int i, int j) { int t = key[i]; key[i] = key[j]; key[j] = t; }
// kind 0: shuffled, 1: sorted, but every 100 neighbors are shuffled among themselves, 2: sorted
static void grow(int n, int kind) {
    for (int i = 0; i < n; i++) key[i] = i;
    if (kind == 0) for (int i = n - 1; i > 0; i--) swap(i, (int)dice(i + 1u));
    if (kind == 1) for (int b = 0; b < n; b += 100) { int m = n - b < 100 ? n - b : 100; for (int i = m - 1; i > 0; i--) swap(b + i, b + (int)dice(i + 1u)); }
    total = most = 0;
    for (int i = 0; i < n; i++) left[i] = right[i] = -1;
    for (int i = 0; i < n; i++) {
        int depth = 1, at = key[0];
        while (i) { int *side = key[i] < at ? &left[at] : &right[at]; depth++; if (*side < 0) { *side = key[i]; break; } at = *side; }
        total += depth; if (depth > most) most = depth;
    }
}
int main(void) {
    int top = 1 << 20; left = malloc(4L * top); right = malloc(4L * top); key = malloc(4L * top);
    puts("kind       keys   trees   signs on average   by formula   levels");
    for (int kind = 0; kind < 3; kind++) for (int n = 256; n <= (kind ? 1 << 14 : top); n *= 4) {
        int trees = kind == 2 ? 1 : n > 100000 ? 5 : 20; double mean = 0, high = 0, h = 0;
        for (int t = 0; t < trees; t++) { grow(n, kind); mean += (double)total / n / trees; high += (double)most / trees; }
        for (int i = 1; i <= n; i++) h += 1.0 / i;
        double formula = kind == 0 ? 2 * (1 + 1.0 / n) * h - 3 : (n + 1) / 2.0;
        printf("%-8s %7d %6d %14.1f ", kind == 0 ? "shuffled" : kind == 1 ? "blocks" : "sorted", n, trees, mean);
        if (kind == 1) printf("%14s", "-"); else printf("%14.1f", formula);
        printf(" %11.1f\n", high);
    }
    // 1,000,000 shuffled keys: how many nodes to expect on each level. free places on level k: coefficients of the product of (j + 2z) / (j + 1)
    enum { L = 80 }; static double place[L], node[L + 1]; place[0] = 1; int n = 1000000;
    for (int j = 0; j < n; j++) for (int k = L - 1; k >= 0; k--) place[k] = (place[k] * j + (k ? 2 * place[k - 1] : 0)) / (j + 1);
    double sum = 0; for (int k = L - 2; k >= 0; k--) { node[k] = (node[k + 1] + place[k + 1]) / 2; sum += node[k]; }
    printf("1,000,000 shuffled keys, %.0f nodes in all. Expected on level:\n", sum);
    for (int k = 1; k <= 60; k++) printf("%3d %12.2f of %.3g\n", k, node[k - 1], pow(2, k - 1));
    // exact expected number of levels for 200 shuffled keys
    static double at_most[202][202]; double expect = 0;
    for (int h = 0; h <= 201; h++) { at_most[0][h] = 1; if (h) for (int m = 1; m <= 200; m++) { double p = 0; for (int i = 0; i < m; i++) p += at_most[i][h - 1] * at_most[m - 1 - i][h - 1]; at_most[m][h] = p / m; } expect += 1 - at_most[200][h]; }
    printf("200 shuffled keys: %.2f levels expected, more than 20 in %.2f %% of all orders\n", expect, 100 * (1 - at_most[200][20]));
    double c = 0;
    double lo = 2, hi = 9; for (int i = 0; i < 100; i++) { c = (lo + hi) / 2; if (c * log(2 * M_E / c) > 1) lo = c; else hi = c; }
    printf("c ln(2e / c) = 1 for c = %.4f. c ln n = %.1f for a million\n", c, c * log(1e6));
}
