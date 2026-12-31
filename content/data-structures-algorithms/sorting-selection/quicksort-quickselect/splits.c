// Four ways to split, for whole numbers of 8 bytes. Built and started by bench.py.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#ifndef B
#define B 64                                   // keys in a block
#endif
typedef int64_t key;
static inline __attribute__((always_inline)) void swap(key *x, key *y) { key t = *x; *x = *y; *y = t; }

// Each way: the measure p lies in a[0]. It moves to its final place, and that place is returned.
static long meet(key *a, key *l, key *r, key p) {   // two hands, from l and r until they meet
    for (;;) {
        while (l <= r && *l < p) l++;
        while (l <= r && p < *r) r--;
        if (l >= r) break;
        swap(l++, r--);
    }
    swap(a, r);
    return r - a;
}
static __attribute__((noinline)) long two_hands(key *a, long n) { return meet(a, a + 1, a + n - 1, a[0]); }

static __attribute__((noinline)) long one_hand(key *a, long n) {
    key p = a[0];
    long b = 0;
    for (long i = 1; i < n; i++)
        if (a[i] < p) swap(&a[++b], &a[i]);
    swap(&a[0], &a[b]);
    return b;
}

static __attribute__((noinline)) long one_hand_no_jump(key *a, long n) {
    key p = a[0];
    long b = 0;
    for (long i = 1; i < n; i++) {
        key x = a[i];
        a[i] = a[b + 1];                       // always exchange, needed or not
        a[b + 1] = x;
        b += x < p;                            // 1 or 0: the border moves, or it doesn't
    }
    swap(&a[0], &a[b]);
    return b;
}

static inline int wrong_left(const key *l, key p, unsigned char *offset) {
    int found = 0;
    for (int i = 0; i < B; i++) {
        offset[found] = i;                     // write it down in any case,
        found += !(l[i] < p);                  // and keep it only if the key has to go right
    }
    return found;
}

static inline int wrong_right(const key *r, key p, unsigned char *offset) {
    int found = 0;
    for (int i = 0; i < B; i++) { offset[found] = i; found += !(p < r[-i]); }
    return found;
}

static __attribute__((noinline)) long blocks(key *a, long n) {
    key p = a[0], *l = a + 1, *r = a + n - 1;
    unsigned char left[B], right[B];           // offsets of keys on the wrong side
    int nl = 0, nr = 0, sl = 0, sr = 0;        // how many are open, and where they start
    while (r - l + 1 >= 2 * B) {
        if (nl == 0) { nl = wrong_left(l, p, left); sl = 0; }
        if (nr == 0) { nr = wrong_right(r, p, right); sr = 0; }
        int m = nl < nr ? nl : nr;
#ifdef SHOW
        printf("left  block "); for (int i = 0; i < B; i++) printf("%3lld", (long long)l[i]);
        printf("   offsets"); for (int i = 0; i < nl; i++) printf(" %02x", left[sl + i]);
        printf("\nright block "); for (int i = 0; i < B; i++) printf("%3lld", (long long)r[-i]);
        printf("   offsets"); for (int i = 0; i < nr; i++) printf(" %02x", right[sr + i]);
        printf("\nexchanges: %d\n", m);
#endif
        for (int k = 0; k < m; k++) swap(&l[left[sl + k]], &r[-right[sr + k]]);
        nl -= m; nr -= m; sl += m; sr += m;
        if (nl == 0) l += B;
        if (nr == 0) r -= B;
    }
    return meet(a, l, r, p);                   // the rest, and a half-finished block once more
}

typedef long (*way)(key *, long);
static way ways[] = {one_hand, two_hands, one_hand_no_jump, blocks};
#define WAYS 4

static uint64_t seed = 88172645463325252u;
static uint64_t rnd(void) { seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17; return seed; }

static void sort(key *a, long n, way w) {      // the same frame for all four
    while (n > 16) {
        swap(&a[0], &a[rnd() % n]);
        long m = w(a, n);
        if (m < n - m - 1) { sort(a, m, w); a += m + 1; n -= m + 1; }
        else { sort(a + m + 1, n - m - 1, w); n = m; }
    }
    for (long i = 1; i < n; i++) {
        key x = a[i];
        long j = i;
        for (; j > 0 && x < a[j - 1]; j--) a[j] = a[j - 1];
        a[j] = x;
    }
}

// Merge sort for comparison: the left half is copied to t, then both halves are merged back into a.
static void merge_sort(key *a, key *t, long n, int jump) {
    if (n <= 16) { sort(a, n, one_hand); return; }              // insertion sort, as in the others
    long h = n / 2, i = 0, j = h, k = 0;
    merge_sort(a, t, h, jump);
    merge_sort(a + h, t, n - h, jump);
    memcpy(t, a, h * sizeof *a);
    if (jump)
        while (i < h && j < n) {
            if (a[j] < t[i]) { a[k++] = a[j++]; __asm__ volatile(""); } else { a[k++] = t[i++]; __asm__ volatile(""); }
        }
    else
        while (i < h && j < n) {
            key x = t[i], y = a[j];
            int right = y < x;
            a[k++] = right ? y : x;
            i += !right;
            j += right;
        }
    memcpy(a + k, t + i, (h - i) * sizeof *a);
}

static double now(void) { return (double)clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
static int up(const void *x, const void *y) { key a = *(key *)x, b = *(key *)y; return (a > b) - (a < b); }
static volatile long sink;

static double clock_ghz(void) {                // a chain of additions: one per cycle
    double best = 1e18;
    for (int r = 0; r < 20; r++) {
        uint64_t x = 1;
        double t = now();
        for (long i = 0; i < 2000000; i++) __asm__ volatile("add %0, %0, #1" : "+r"(x));
        t = now() - t;
        if (t < best) best = t;
    }
    return 2000000 / best;
}

static int test(void) {                        // every list of up to 7 keys from 0 to 3, and long ones with many equal keys
    long lists = 0;
    for (int n = 1; n <= 7; n++)
        for (int code = 0; code < 1 << (2 * n); code++, lists++)
            for (int w = 0; w < WAYS; w++) {
                key a[7], c[4] = {0};
                for (int i = 0; i < n; i++) c[a[i] = code >> 2 * i & 3]++;
                key p = a[0];
                long m = ways[w](a, n);
                for (int i = 0; i < n; i++) { c[a[i]]--; if ((i < m && a[i] > p) || (i > m && a[i] < p) || (i == m && a[i] != p)) return 1; }
                for (int v = 0; v < 4; v++) if (c[v]) return 1;
            }
    static key a[2000], b[2000];
    long longer = 0;
    for (long n = 1; n < 2000; n += 7)
        for (int kinds = 1; kinds < 5000; kinds *= 3, longer++)
            for (int w = 0; w < WAYS; w++) {
                for (long i = 0; i < n; i++) a[i] = b[i] = rnd() % kinds;
                sort(a, n, ways[w]);
                qsort(b, n, sizeof *b, up);
                if (memcmp(a, b, n * sizeof *a)) return 1;
            }
    printf("%ld short lists split and %ld longer ones sorted, each in 4 ways: all right\n", lists, longer);
    return 0;
}

int main(int argc, char **argv) {
    const char *word = argc > 1 ? argv[1] : "";
#ifdef SHOW
    key s[17] = {9, 4, 12, 7, 15, 1, 10, 3, 8, 13, 2, 17, 11, 6, 16, 5, 14};
    printf("measure 9\n");
    long at = blocks(s, 17);
    printf("afterwards "); for (int i = 0; i < 17; i++) printf(i == at ? " [%lld]" : " %lld", (long long)s[i]);
    printf("\n");
    return 0;
#endif
    if (!strcmp(word, "test")) return test();
    long n = 1000000;
    key *src = malloc(n * sizeof *src), *a = malloc(n * sizeof *a), *in_order = malloc(n * sizeof *a);
    for (long i = 0; i < n; i++) src[i] = in_order[i] = (key)(rnd() >> 1);
    qsort(in_order, n, sizeof *a, up);
    printf("clock %.2f GHz\n", clock_ghz());
    if (!strcmp(word, "share")) {
        int share[] = {1, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 95, 99};
        double best[13][WAYS];
        for (int q = 0; q < 13; q++) for (int w = 0; w < WAYS; w++) best[q][w] = 1e18;
        for (int round = 0; round < 25; round++)
            for (int q = 0; q < 13; q++)
                for (int w = 0; w < WAYS; w++) {
                    memcpy(a, src, n * sizeof *a);
                    a[0] = in_order[n / 100 * share[q]];
                    double t = now();
                    sink = ways[w](a, n);
                    t = (now() - t) / n;
                    if (t < best[q][w]) best[q][w] = t;
                }
        printf("ns per key\nsmaller than the measure    one hand   two hands   one, no jump   blocks of %d\n", B);
        for (int q = 0; q < 13; q++)
            printf("%21d %% %13.2f %11.2f %14.2f %14.2f\n", share[q], best[q][0], best[q][1], best[q][2], best[q][3]);
        for (int q = 2; q <= 10; q += 4) {         // 10, 50 and 90 %
            double wrong = share[q] <= 50 ? share[q] / 100.0 : 1 - share[q] / 100.0, ns = (best[q][1] - best[q][3]) / wrong;
            printf("at %d %%: (two hands - blocks) / %.1f wrong guesses per key = %.1f ns, %.0f cycles\n", share[q], wrong, ns, ns * 2.44);
        }
    } else if (!strcmp(word, "sort")) {
        double best[2][WAYS + 3];
        const char *names[] = {"one hand", "two hands", "one hand, no jump", "blocks", "merge sort", "merge sort, no jump", "qsort of macOS"};
        key *t2 = malloc(n / 2 * sizeof *t2);
        memset(t2, 1, n / 2 * sizeof *t2);
        for (int k = 0; k < 2; k++) for (int w = 0; w < WAYS + 3; w++) best[k][w] = 1e18;
        for (int round = 0; round < 9; round++)
            for (int k = 0; k < 2; k++)
                for (int w = 0; w < WAYS + 3; w++) {
                    memcpy(a, k ? in_order : src, n * sizeof *a);
                    double t = now();
                    if (w < WAYS) sort(a, n, ways[w]); else if (w < WAYS + 2) merge_sort(a, t2, n, w == WAYS); else qsort(a, n, sizeof *a, up);
                    t = (now() - t) / 1e6;
                    if (memcmp(a, in_order, n * sizeof *a)) return 1;
                    if (t < best[k][w]) best[k][w] = t;
                }
        printf("1,000,000 numbers, ms   mixed  in order\n");
        for (int w = 0; w < WAYS + 3; w++) printf("%-22s %6.1f %9.1f\n", names[w], best[0][w], best[1][w]);
    } else return 2;
    return 0;
}
