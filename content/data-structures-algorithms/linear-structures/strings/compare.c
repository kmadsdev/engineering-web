// Compares texts in several ways and times it. Started by compare.py, or: cc -O2 -o compare compare.c && ./compare token
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static volatile size_t zero = 0, sink;

__attribute__((noinline)) int loop(const char *a, const char *b, size_t n) {       // stops at the first difference
    for (size_t i = 0; i < n; i++) if (a[i] != b[i]) return 1;
    return 0;
}
__attribute__((noinline)) int whole(const char *a, const char *b, size_t n) {      // always looks at all of it
    unsigned char d = 0;
    for (size_t i = 0; i < n; i++) d |= a[i] ^ b[i];
    return d != 0;
}
typedef int (*way)(const char *, const char *, size_t);
static int (*volatile from_library)(const void *, const void *, size_t) = memcmp;   // volatile: the compiler must call it
static int library(const char *a, const char *b, size_t n) { return from_library(a, b, n) != 0; }

static void token(size_t n, size_t step, int times) {
    static char a[4096], b[4096];
    way ways[] = {loop, library, whole};
    printf("%zu bytes: first difference at,loop,memcmp,constant\n", n);
    for (size_t d = 0; d <= n; d += step) {
        memset(a, 'x', n); memcpy(b, a, n);
        if (d < n) b[d] = 'y';
        double best[3] = {1e9, 1e9, 1e9};
        for (int round = 0; round < 60; round++) for (int w = 0; w < 3; w++) {
            size_t z = zero, mask = zero, sum = 0;
            double t = now();
            for (int i = 0; i < times; i++) { int r = ways[w](a + z, b + z, n); sum += r; z = r & mask; }  // each waits for the last
            t = (now() - t) / times;
            if (t < best[w]) best[w] = t;
            if (sum != (d < n) * (size_t)times) abort();
            sink += sum;
        }
        if (d < n) printf("%zu,%.1f,%.1f,%.1f\n", d, best[0], best[1], best[2]);
        else printf("no difference,%.1f,%.1f,%.1f\n", best[0], best[1], best[2]);
    }
}

typedef struct { const char *ptr; size_t len; } plain;                             // 16 bytes: address, length
typedef struct { uint32_t len; char prefix[4]; union { const char *ptr; char rest[8]; } u; } german;   // 16 bytes too
static german pack(const char *p, uint32_t len) {
    german g; memset(&g, 0, sizeof g); g.len = len;
    if (len <= 12) memcpy(g.prefix, p, len);
    else { memcpy(g.prefix, p, 4); g.u.ptr = p; }
    return g;
}
static inline int same_plain(const plain *a, const plain *b) { return a->len == b->len && memcmp(a->ptr, b->ptr, a->len) == 0; }
static inline int same_german(const german *a, const german *b) {
    uint64_t x, y;
    memcpy(&x, a, 8); memcpy(&y, b, 8);
    if (x != y) return 0;                                                          // length and first four letters
    memcpy(&x, &a->u, 8); memcpy(&y, &b->u, 8);
    if (x == y) return 1;
    return a->len > 12 && memcmp(a->u.ptr + 4, b->u.ptr + 4, a->len - 4) == 0;
}
static uint64_t seed = 42;
static uint32_t rnd(void) { seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17; return seed >> 32; }

static void prefix(void) {
    enum { N = 1000000, SLOT = 64 };
    const char *names[] = {"24 letters, first ones differ", "24 letters, all begin with http", "12 letters, first ones differ"};
    char *heap = malloc((size_t)N * SLOT);
    plain *p = malloc(N * sizeof *p); german *g = malloc(N * sizeof *g); int *place = malloc(N * sizeof *place);
    printf("a million texts against one,address and length,with prefix,found\n");
    for (int k = 0; k < 3; k++) {
        uint32_t len = k == 2 ? 12 : 24;
        for (int i = 0; i < N; i++) place[i] = i;
        for (int i = N - 1; i > 0; i--) { int j = rnd() % (i + 1), t = place[i]; place[i] = place[j]; place[j] = t; }
        for (int i = 0; i < N; i++) {
            char *s = heap + (size_t)place[i] * SLOT;
            for (uint32_t c = 0; c < len; c++) s[c] = 'a' + rnd() % 26;
            if (k == 1) memcpy(s, "http", 4);
            p[i] = (plain){s, len}; g[i] = pack(s, len);
        }
        char wanted[24]; memcpy(wanted, p[N / 2].ptr, len);                        // a copy at another address
        plain wp = {wanted, len}; german wg = pack(wanted, len);
        double best[2] = {1e9, 1e9}; size_t found[2] = {0, 0};
        for (int round = 0; round < 15; round++) for (int w = 0; w < 2; w++) {
            size_t f = 0; double t = now();
            if (w == 0) for (int i = 0; i < N; i++) f += same_plain(&p[i], &wp);
            else for (int i = 0; i < N; i++) f += same_german(&g[i], &wg);
            t = (now() - t) / N;
            if (t < best[w]) best[w] = t;
            found[w] = f;
        }
        if (found[0] != found[1] || found[0] != 1) abort();
        printf("%s,%.2f,%.2f,%zu\n", names[k], best[0], best[1], found[0]);
    }
}
int main(int n, char **a) { if (n > 1 && !strcmp(a[1], "prefix")) prefix(); else { token(64, 8, 10000); token(4096, 1024, 2000); } return 0; }
