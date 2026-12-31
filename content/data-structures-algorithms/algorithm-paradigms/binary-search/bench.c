// Time of one search by length, see bench.py. ./bench check compares all searches with the walk on small lists.
#include "search.h"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <pthread.h>
enum { Q = 1 << 17, ROUNDS = 3 };
static u64 q[Q];
static volatile u64 zero_ = 0, sink;                 // sink: the compiler must not drop a search whose answer nobody uses
static u64 seed = 42;
static u64 rnd(void) { seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17; return seed; }
static double now(void) { return clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
static u64 *mem(size_t n) { void *p; if (posix_memalign(&p, 16384, n * 8)) abort(); memset(p, 0, n * 8); return p; }

// Each question waits for the answer before it, so this is the time of one search, not of many overlapping ones.
#define TIME(best, hits, call) do { u64 z_ = zero_, r_ = 0, h_ = 0; double t_ = now(); \
    for (size_t i_ = 0; i_ < Q; i_++) { u64 x = q[i_] + (r_ & z_); r_ = (u64)(call); h_ += r_; } \
    t_ = (now() - t_) / Q; if (t_ < best) best = t_; hits = h_; sink = h_; } while (0)

static int cut(const u64 *a, size_t n, u64 x, int looks) {      // branchless, stopped after some looks
    const u64 *p = a;
    while (n > 1 && looks-- > 0) { size_t half = n / 2; p = p[half - 1] < x ? p + half : p; n -= half; }
    return (uintptr_t)p >> 3 & 1;
}
static int bits_for(size_t n) { int b = 1; while (((size_t)1 << b) < 2 * n) b++; return b; }

static double cycle(void) {                       // ns per clock cycle: 8 additions that wait for each other take 8 cycles
    double best = 1e9;
    for (int r = 0; r < 9; r++) {
        u64 n = 2000000; double t = now();
        __asm__ volatile("1: add x10, x10, #1\n add x10, x10, #1\n add x10, x10, #1\n add x10, x10, #1\n add x10, x10, #1\n add x10, x10, #1\n"
                         "add x10, x10, #1\n add x10, x10, #1\n subs %0, %0, #1\n b.ne 1b" : "+r"(n) : : "x10", "cc");
        t = (now() - t) / 16e6; if (t < best) best = t;
    }
    return best;
}

static int check(void) {
    long asked = 0, lists = 0; int d[8] = {0};
    for (int n = 0; n <= 8; n++) {
        memset(d, 0, sizeof d);
        for (;;) {                                               // every sorted list over 2, 4 .. 16
            u64 a[9], b[9 * 16] = {0}, t[32] = {0};
            for (int i = 0; i < n; i++) { a[i] = 2 * d[i] + 2; put(t, 5, a[i]); }
            lay_out(a, b, n, 0, 1); lists++;
            for (u64 x = 1; x <= 17; x++, asked++) {
                int w = walk(a, n, x);
                if (branchy(a, n, x) != w || (n && (branchless(a, n, x) != w || fetching(a, n, x) != w)) || eytzinger(b, n, x) != w || hashed(t, 5, x) != w) abort();
            }
            int i = n - 1; while (i >= 0 && d[i] == 7) i--;
            if (i < 0) break;
            for (int v = d[i] + 1; i < n; i++) d[i] = v;
        }
    }
    printf("%ld lists, %ld questions, 6 searches, no difference\n", lists, asked);
    return 0;
}

static const size_t sizes[] = {4, 8, 16, 32, 64, 100, 250, 1000, 4000, 16000, 64000, 250000, 1000000, 4000000, 16000000, 32000000};
static const size_t pair[] = {1000000, 1048576, 32000000, 33554432};
enum { SIZES = sizeof sizes / sizeof *sizes, PASSES = 3, LOOKS = 24 };
static double T[SIZES][5], same[2][2], len[4][3], upto[LOOKS + 1], clock_ = 1e9;

int main(int argc, char **argv) {
    if (argc > 1 && !strcmp(argv[1], "check")) return check();
    pthread_set_qos_class_self_np(QOS_CLASS_USER_INTERACTIVE, 0);
    const size_t N = 32000000, N2 = (size_t)1 << 25;
    u64 *a = mem(N2), *b = mem(N2 + 1), *t = mem(N2 * 2);
    a[0] = 2; for (size_t i = 1; i < N2; i++) a[i] = a[i - 1] + 2 + 2 * (rnd() % 8);     // even keys, uneven gaps
    for (int i = 0; i < SIZES * 5; i++) T[0][i] = 1e9;
    for (int i = 0; i < 4; i++) same[0][i] = 1e9;
    for (int i = 0; i < 12; i++) len[0][i] = 1e9;
    for (int i = 0; i <= LOOKS; i++) upto[i] = 1e9;

    for (int pass = 0; pass < PASSES; pass++) {                  // everything three times, so that one slow second spoils nothing
        double c = cycle(); if (c < clock_) clock_ = c;
        for (int l = 0; l < SIZES; l++) {
            size_t n = sizes[l]; int bits = bits_for(n); u64 hit[5] = {0};
            memset(t, 0, sizeof(u64) << bits); for (size_t i = 0; i < n; i++) put(t, bits, a[i]);
            lay_out(a, b, n, 0, 1);
            for (int i = 0; i < Q; i++) q[i] = a[rnd() % n] + (rnd() >> 40 & 1);         // one half is in the list, one half isn't
            for (int r = 0; r < ROUNDS; r++) {
                if (n <= 1000) TIME(T[l][0], hit[0], walk(a, n, x));
                TIME(T[l][1], hit[1], branchy(a, n, x)); TIME(T[l][2], hit[2], branchless(a, n, x));
                TIME(T[l][3], hit[3], eytzinger(b, n, x)); TIME(T[l][4], hit[4], hashed(t, bits, x));
            }
            if (hit[1] != hit[2] || hit[1] != hit[3] || hit[1] != hit[4] || (n <= 1000 && hit[0] != hit[1])) abort();
        }
        volatile size_t thousand = 1000; size_t k = thousand;    // the compiler must not know the length
        for (int s = 0; s < 2; s++) {
            for (int i = 0; i < Q; i++) q[i] = s ? a[700] : a[rnd() % k] + (rnd() >> 40 & 1);
            u64 h1 = 0, h2 = 1;
            for (int r = 0; r < ROUNDS; r++) { TIME(same[s][0], h1, branchy(a, k, x)); TIME(same[s][1], h2, branchless(a, k, x)); }
            if (h1 != h2) abort();
        }
        for (int s = 0; s < 4; s++) {
            size_t n = pair[s]; u64 h1 = 0, h2 = 1, h3 = 2;
            for (int i = 0; i < Q; i++) q[i] = a[rnd() % n] + (rnd() >> 40 & 1);
            for (int r = 0; r < ROUNDS; r++) { TIME(len[s][0], h1, branchy(a, n, x)); TIME(len[s][1], h2, branchless(a, n, x)); TIME(len[s][2], h3, fetching(a, n, x)); }
            if (h1 != h2 || h1 != h3) abort();
        }
        for (int i = 0; i < Q; i++) q[i] = a[rnd() % N];
        u64 odd = 0;
        for (int r = 0; r < 2 * ROUNDS; r++) for (int j = 0; j <= LOOKS; j++) TIME(upto[j], odd, cut(a, N, x, j));
        if (odd > Q || upto[LOOKS] < upto[1]) abort();
    }

    printf("fastest clock seen %.1f GHz, one cycle %.2f ns\n\n", 1 / clock_, clock_);
    printf("ns for one search, fastest of %d rounds with %d questions\n", PASSES * ROUNDS, Q);
    printf("     keys        size    walk  branch  no branch  eytzinger    hash\n");
    for (int l = 0; l < SIZES; l++) {
        size_t n = sizes[l]; char w[16] = "-", size[16];
        if (n <= 1000) snprintf(w, 16, "%.1f", T[l][0]);
        n * 8 < 1000 ? snprintf(size, 16, "%zu B", n * 8) : n * 8 < 1000000 ? snprintf(size, 16, "%zu KB", n * 8 / 1000) : snprintf(size, 16, "%zu MB", n * 8 / 1000000);
        printf("%9zu  %10s  %6s  %6.1f  %9.1f  %9.1f  %6.1f\n", n, size, w, T[l][1], T[l][2], T[l][3], T[l][4]);
    }
    printf("\ncontrol 1: 1,000 keys, all in the L1 cache    branch  no branch\n");
    for (int s = 0; s < 2; s++) printf("  %-43s  %5.1f  %9.1f\n", s ? "always the same question" : "random questions", same[s][0], same[s][1]);
    printf("\ncontrol 2: length and fetching ahead          branch  no branch  no branch, fetched ahead\n");
    for (int s = 0; s < 4; s++) printf("  %8zu keys%30s  %5.1f  %9.1f  %12.1f\n", pair[s], s & 1 ? "(a power of two)" : "", len[s][0], len[s][1], len[s][2]);
    printf("\nlook by look, no branch, %zu keys\n look  keys left  time so far  this look\n", N);
    for (int j = 1; j <= LOOKS; j++) printf("%5d  %9zu  %11.1f  %9.1f\n", j, (N + ((size_t)1 << j) - 1) >> j, upto[j], upto[j] - upto[j - 1]);
    static const int part[] = {0, 7, 11, 16, 20, 24};
    for (int g = 0; g < 5; g++) printf("looks %2d to %2d together %6.1f ns\n", part[g] + 1, part[g + 1], upto[part[g + 1]] - upto[part[g]]);
    return 0;
}
