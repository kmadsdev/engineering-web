// One choice among N cases, 262,144 times: jump table, tree of compares, chain of compares. Started by jump.py.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define N 262144
#define R4(X, b)  X(b) X(b + 1) X(b + 2) X(b + 3)
#define R8(X, b)  R4(X, b) R4(X, b + 4)
#define R16(X, b) R8(X, b) R8(X, b + 8)
#define R32(X, b) R16(X, b) R16(X, b + 16)
#define R64(X, b) R32(X, b) R32(X, b + 32)
// The work of case i: add i + 1. As assembly text, so that clang can't replace the cases by a table of numbers.
#define WORK(i) __asm__ volatile("add %0, %0, %1" : "+r"(sum) : "I"((i) + 1));
#define CASE(i) case (i): WORK(i) break;
#define PLAIN(i) if (k == (i)) WORK(i) else
#define HIDE(i) __asm__ volatile("" : "+r"(k)); if (k == (i)) { WORK(i) continue; }   // clang may not join the compares
#define LOOP(name, body) __attribute__((noinline)) uint64_t name(const uint8_t *v) { \
    uint64_t sum = 0; for (long n = 0; n < N; n++) { uint64_t k = v[n]; body } return sum; }
#ifdef TREE                                                     // compiled a second time, with -fno-jump-tables
#define T(n) LOOP(tree##n, switch (k) { R##n(CASE, 0) })
T(4) T(8) T(16) T(32) T(64)
#else
#define T(n) LOOP(table##n, switch (k) { R##n(CASE, 0) }) LOOP(plain##n, R##n(PLAIN, 0) {}) LOOP(chain##n, R##n(HIDE, 0)) \
             uint64_t tree##n(const uint8_t *v);
T(4) T(8) T(16) T(32) T(64)

typedef uint64_t (*fn)(const uint8_t *);
static fn f[3][5] = {{table4, table8, table16, table32, table64}, {tree4, tree8, tree16, tree32, tree64}, {chain4, chain8, chain16, chain32, chain64}};
static fn g[5] = {plain4, plain8, plain16, plain32, plain64};
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }

int main(int argc, char **argv) {
    int rounds = argc > 1 ? atoi(argv[1]) : 40, sizes[] = {4, 8, 16, 32, 64};
    static uint8_t v[2][5][N];
    static double best[2][5][3];
    uint64_t x = 88172645463325252ull;
    for (int s = 0; s < 5; s++) for (long n = 0; n < N; n++) {
        x ^= x << 13; x ^= x >> 7; x ^= x << 17;
        v[0][s][n] = (x >> 32) % sizes[s];                      // can't be guessed
        v[1][s][n] = n % sizes[s];                              // 0, 1, 2 ... and again
    }
    for (int r = 0; r < rounds; r++) for (int o = 0; o < 2; o++) for (int s = 0; s < 5; s++) {
        uint64_t want = g[s](v[o][s]);
        for (int d = 0; d < 3; d++) {
            double t = now(); uint64_t got = f[d][s](v[o][s]); t = (now() - t) / N;
            if (got != want) { puts("wrong sum"); return 1; }
            if (!r || t < best[o][s][d]) best[o][s][d] = t;
        }
    }
    puts("ns per choice      random order          repeating order 0, 1, 2 ...\ncases   table   tree  chain          table   tree  chain");
    for (int s = 0; s < 5; s++) {
        printf("%5d", sizes[s]);
        for (int o = 0; o < 2; o++) printf("%*.2f %6.2f %6.2f", o ? 15 : 8, best[o][s][0], best[o][s][1], best[o][s][2]);
        puts("");
    }
}
#endif
