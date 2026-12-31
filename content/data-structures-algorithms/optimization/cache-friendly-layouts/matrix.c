/* The order of loops. python3 measure.py matrix product | tiles | sizes | pages | check */
#include "common.h"
#define NOINLINE __attribute__((noinline))
typedef double *restrict M;
#define FOR(i, end) for (int i = 0; i < end; i++)
/* C = A x B, all n x n. Each order does the first `part` rounds of its outer loop */
#define ORDER(name) NOINLINE static void name(int n, int part, M C, const double *restrict A, const double *restrict B)
ORDER(ijk) { FOR(i, part) FOR(j, n) { double s = 0; FOR(k, n) s += A[i * n + k] * B[k * n + j]; C[i * n + j] = s; } }
ORDER(ijk_turned) { FOR(i, part) FOR(j, n) { double s = 0; FOR(k, n) s += A[i * n + k] * B[j * n + k]; C[i * n + j] = s; } }   /* B is turned: both walk across */
/* four sums at once: an addition no longer waits for the one before it */
#define FOUR(name, b) ORDER(name) { FOR(i, part) FOR(j, n) { double s[4] = {0}; int k = 0; for (; k + 3 < n; k += 4) for (int q = 0; q < 4; q++) s[q] += A[i * n + k + q] * b; double t = s[0] + s[1] + s[2] + s[3]; for (int q = 0; k < n; k++) t += A[i * n + k + q] * b; C[i * n + j] = t; } }
FOUR(ijk_four, B[(k + q) * n + j])
FOUR(ijk_turned_four, B[j * n + k + q])
ORDER(jki) { FOR(j, part) FOR(k, n) { double b = B[k * n + j]; FOR(i, n) C[i * n + j] += A[i * n + k] * b; } }
ORDER(ikj) { FOR(i, part) FOR(k, n) { double a = A[i * n + k]; FOR(j, n) C[i * n + j] += a * B[k * n + j]; } }
ORDER(ikj1) { FOR(i, part) FOR(k, n) { double a = A[i * n + k]; SCALAR FOR(j, n) C[i * n + j] += a * B[k * n + j]; } }
ORDER(tiled) {
    enum { T = 100 };
    for (int K = 0; K < n; K += T) for (int J = 0; J < n; J += T) FOR(i, part)
        for (int k = K; k < K + T && k < n; k++) { double a = A[i * n + k]; int end = J + T < n ? J + T : n; for (int j = J; j < end; j++) C[i * n + j] += a * B[k * n + j]; }
}
/* turning a matrix: to[j][i] = from[i][j]. Rows start `row` numbers apart */
static double *from, *to;
NOINLINE static void turn(int n, int row, int high, int wide) {
    for (int I = 0; I < n; I += high) for (int J = 0; J < n; J += wide)
        for (int i = I; i < n && i < I + high; i++) SCALAR for (int j = J; j < J + wide && j < n; j++) to[(size_t)j * row + i] = from[(size_t)i * row + j];
}
static void halves(int row, int i0, int i1, int j0, int j1) {   /* cuts the longer side until 16 are left, and knows no cache */
    if (i1 - i0 <= 16 && j1 - j0 <= 16) { for (int i = i0; i < i1; i++) SCALAR for (int j = j0; j < j1; j++) to[(size_t)j * row + i] = from[(size_t)i * row + j]; }
    else if (i1 - i0 >= j1 - j0) { int m = (i0 + i1) / 2; halves(row, i0, m, j0, j1); halves(row, m, i1, j0, j1); }
    else { int m = (j0 + j1) / 2; halves(row, i0, i1, j0, m); halves(row, i0, i1, m, j1); }
}
NOINLINE static void down(int n, int row) { double s = 0; FOR(j, n) SCALAR FOR(i, n) s += from[(size_t)i * row + j]; sink = (int64_t)s; }   /* only reads */
static void turned(int n, int row) { for (int i = 0; i < n; i += 7) for (int j = 0; j < n; j += 5) if (to[(size_t)j * row + i] != from[(size_t)i * row + j]) { puts("WRONG"); exit(1); } }

static double *A, *B, *Bt, *C, *want;
static void matrices(int n) {
    size_t size = (size_t)n * n * 8; A = room(size); B = room(size); Bt = room(size); C = room(size); want = room(size);
    FOR(i, n) FOR(j, n) { A[i * n + j] = (i * 3 + j) % 17; B[i * n + j] = Bt[j * n + i] = (i + j * 5) % 13; }
}
static struct { const char *name; void (*run)(int, int, M, const double *restrict, const double *restrict); } O[] = {
    {"i j k: across A, down B", ijk}, {"  the same with four sums", ijk_four},
    {"i j k, B turned: across, across", ijk_turned}, {"  the same with four sums", ijk_turned_four}, {"j k i: down C, down A", jki},
    {"i k j: across, one number at a time", ikj1}, {"i k j: across, two at a time", ikj}, {"i k j in tiles of 100 x 100", tiled}};
#define ORDERS 8
#define SECOND(v) (O[v].run == ijk_turned || O[v].run == ijk_turned_four ? Bt : B)

int main(int argc, char **argv) {
    const char *what = argc > 1 ? argv[1] : "check"; double start = now(); int rounds = 0;
    if (!strcmp(what, "check")) {
        FOR(n, 131) { if (n < 1) continue;
            matrices(n); size_t size = (size_t)n * n * 8;
            FOR(v, ORDERS) { memset(C, 0, size); O[v].run(n, n, C, A, SECOND(v)); if (!v) memcpy(want, C, size); else if (memcmp((void *)want, (void *)C, size)) return printf("%s: WRONG\n", O[v].name), 1; }
            munmap(A, size); munmap(B, size); munmap(Bt, size); munmap(C, size); munmap(want, size);
        }
        puts("130 sizes from 1 to 130: eight ways, equal products");
        return 0;
    }
    if (!strcmp(what, "product")) {
        enum { N = 1500, PART = 75 }; double t[ORDERS] = {0}; matrices(N);
        for (; now() - start < 10e9 || rounds < 2; rounds++) FOR(v, ORDERS) {
            memset(C, 0, (size_t)N * N * 8); double b = now(); O[v].run(N, PART, C, A, SECOND(v)); keep(&t[v], now() - b);
        }
        printf("1500 x 1500 doubles, 75 of 1500 outer rounds, smallest of %d runs\n%-38s %12s %14s\n", rounds, "order", "ns per step", "whole product");
        FOR(v, ORDERS) printf("%-38s %12.2f %12.1f s\n", O[v].name, t[v] / N / N / PART, t[v] / PART * N / 1e9);
    } else {
        size_t most = 4112; from = room(most * most * 8); to = room(most * most * 8);
        for (size_t i = 0; i < most * most; i++) from[i] = (double)(i % 1000003);
        if (!strcmp(what, "tiles")) {
            static const int T[] = {1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 4096}, S[] = {4000, 4096}; double t[2][13] = {{0}};
            for (; now() - start < 11e9 || rounds < 3; rounds++) FOR(s, 2) FOR(k, 13) {
                int n = S[s]; double b = now();
                if (k < 12) turn(n, n, T[k], T[k]); else halves(n, 0, n, 0, n);
                keep(&t[s][k], (now() - b) / n / n); if (!rounds) turned(n, n);
            }
            printf("turning a matrix of doubles, ns per number, smallest of %d rounds\n%10s %12s %12s\n", rounds, "tile", "4000 x 4000", "4096 x 4096");
            FOR(k, 11) printf("%10d %12.2f %12.2f\n", T[k], t[0][k], t[1][k]);
            printf("%10s %12.2f %12.2f\n%10s %12.2f %12.2f\n", "no tiles", t[0][11], t[1][11], "halves", t[0][12], t[1][12]);
        } else if (!strcmp(what, "pages")) {      /* 500 numbers go into each of `rows` rows, column by column. Only the distance of the rows differs */
            enum { K = 11 }; static const int W[K] = {1000, 2000, 2400, 2800, 3200, 3600, 4000, 5000, 6000, 7000, 8000}, D[] = {4000, 1000, 502}; double t[3][K] = {{0}};
            for (; now() - start < 9e9; rounds++) FOR(k, K) FOR(d, 3) {
                if ((size_t)W[k] * D[d] > most * most) continue;
                double b = now(); for (int i = 0; i < 500; i++) SCALAR for (int j = 0; j < W[k]; j++) to[(size_t)j * D[d] + i] = from[(size_t)i * 8002 + j];
                keep(&t[d][k], (now() - b) / 500 / W[k]);
                if (!rounds) for (int j = 0; j < W[k]; j += 7) if (to[(size_t)j * D[d] + 499] != from[(size_t)499 * 8002 + j]) return puts("WRONG"), 1;
            }
            printf("writing down the columns, ns per number, smallest of %d rounds\n%6s %16s %16s %16s\n%6s %16s %16s %16s\n", rounds, "", "32,000 bytes", "8,000 bytes", "4,016 bytes", "rows", "from row to row", "from row to row", "from row to row");
            FOR(k, K) { printf("%6d", W[k]); FOR(d, 3) if (t[d][k]) printf(" %16.2f", t[d][k]); else printf(" %16s", "-"); puts(""); }
        } else {
            static const int S[] = {1000, 1022, 1024, 1026, 2000, 2032, 2046, 2047, 2048, 2049, 2050, 2064, 2096, 3000, 3070, 3072, 3074};
            enum { K = sizeof S / sizeof *S }; double t[K] = {0}, u[6] = {0};
            for (; now() - start < 11e9; rounds++) {
                FOR(k, K) { double b = now(); turn(S[k], S[k], S[k], S[k]); keep(&t[k], (now() - b) / S[k] / S[k]); if (!rounds) turned(S[k], S[k]); }
                FOR(k, 6) {
                    double b = now(); int n = k == 5 ? 2050 : 2048;
                    if (k < 4) turn(2048, k ? 2048 : 2050, k < 2 ? 2048 : k == 2 ? 16 : 8, k < 2 ? 2048 : k == 2 ? 16 : 8); else down(n, n);
                    keep(&u[k], (now() - b) / n / n); if (!rounds && k < 4) turned(2048, k ? 2048 : 2050);
                }
            }
            printf("turning n x n doubles without tiles, ns per number, smallest of %d rounds\n%8s %8s\n", rounds, "n", "ns");
            FOR(k, K) printf("%8d %8.2f\n", S[k], t[k]);
            printf("%-52s %6.2f\n%-52s %6.2f\n%-52s %6.2f\n%-52s %6.2f\n%-52s %6.2f\n", "2048, two unused numbers at the end of each row", u[0], "2048, tiles of 16", u[2], "2048, tiles of 8", u[3], "2048, only reading, column by column", u[4], "2050, only reading, column by column", u[5]);
        }
    }
    printf("clock %.2f GHz\n", clock_ghz());
}
