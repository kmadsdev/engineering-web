/* The same graph under three numberings of its vertices: time per visit, and bytes per edge when gaps are stored.
   16,000,000 vertices with 8 edges each: 7 to somebody within 500 places, 1 to anybody.
   xcrun --sdk macosx cc -O2 -o order order.c && ./order */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define N 16000000u
#define D 8u
#define M (N * D)
typedef uint32_t u32;
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static uint64_t rng = 88172645463325252ull;
static u32 pick(u32 below) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return (u32)(((rng >> 32) * below) >> 32); }
static void sort(u32 *r) { for (u32 i = 1; i < D; i++) { u32 x = r[i], j = i; for (; j && r[j - 1] > x; j--) r[j] = r[j - 1]; r[j] = x; } }
static u32 *relabel(const u32 *t, const u32 *id) {                      /* id[old] = new. Every vertex has D edges, so row u begins at u * D */
    u32 *out = malloc(4ull * M);
    for (u32 u = 0; u < N; u++) {
        u32 *r = out + (size_t)id[u] * D;
        for (u32 i = 0; i < D; i++) r[i] = id[t[(size_t)u * D + i]];
        sort(r);
    }
    return out;
}
static struct graph { const char *name; u32 *t; uint8_t *z; double bytes, visit, decode; } g[3];
static void pack(struct graph *a, const char *name, u32 *t) {           /* gaps: 7 bits per byte, the top bit says "goes on" */
    uint8_t *p = a->z = malloc(5ull * M); a->name = name; a->t = t; a->visit = a->decode = 1e18;
    for (u32 u = 0; u < N; u++) for (u32 i = 0, last = u; i < D; i++) { /* an edge can stand here twice, so a gap can be 0 and no 1 is taken off */
        int32_t gap = (int32_t)(t[(size_t)u * D + i] - last); last = t[(size_t)u * D + i];
        u32 x = i ? (u32)gap : ((u32)gap << 1) ^ (u32)(gap >> 31);      /* the first gap counts from u and can be negative */
        while (x > 127) { *p++ = (uint8_t)(x | 128); x >>= 7; }
        *p++ = (uint8_t)x;
    }
    a->bytes = (double)(p - a->z) / M;
}
static void measure(struct graph *a, const u32 *value) {                /* one round. Every value is 1, so each sum must be M */
    const u32 *t = a->t; const uint8_t *q = a->z; uint64_t s = 0, s2 = 0;
    __asm__ volatile("" : "+r"(value), "+r"(t) : : "memory");           /* hides from the compiler that every value is 1 */
    double b = now();
    for (u32 e = 0; e < M; e++) s += value[t[e]];
    b = (now() - b) / M; if (b < a->visit) a->visit = b;
    b = now();
    for (u32 u = 0; u < N; u++) for (u32 i = 0, v = u; i < D; i++) {
        u32 x = 0, shift = 0; uint8_t y;
        do { y = *q++; x |= (u32)(y & 127) << shift; shift += 7; } while (y & 128);
        v += i ? x : (x >> 1) ^ (0u - (x & 1));
        s2 += value[v];
    }
    b = (now() - b) / M; if (b < a->decode) a->decode = b;
    if (s != M || s2 != M) { printf("another sum\n"); exit(1); }
}
int main(void) {
    u32 *near_ = malloc(4ull * M), *id = malloc(4ull * N), *value = malloc(4ull * N);
    for (u32 u = 0; u < N; u++) for (u32 i = 0; i < D; i++)
        near_[(size_t)u * D + i] = i ? (u + N - 500 + pick(1001)) % N : pick(N);
    for (u32 u = 0; u < N; u++) { sort(near_ + (size_t)u * D); value[u] = 1; id[u] = u; }
    pack(&g[0], "by neighborhood", near_);
    for (u32 u = N - 1; u > 0; u--) { u32 o = pick(u + 1), x = id[u]; id[u] = id[o]; id[o] = x; }
    u32 *mixed = relabel(near_, id);
    pack(&g[1], "shuffled", mixed);
    double t = now();
    u32 *queue = malloc(4ull * N); memset(id, 255, 4ull * N); u32 end = 0;
    for (u32 s = 0; s < N; s++) if (id[s] == UINT32_MAX) {              /* number them in the order in which a walk from s meets them */
        u32 at = end; id[s] = end; queue[end++] = s;
        while (at < end) { u32 u = queue[at++]; for (u32 i = 0; i < D; i++) { u32 v = mixed[(size_t)u * D + i]; if (id[v] == UINT32_MAX) { id[v] = end; queue[end++] = v; } } }
    }
    u32 *again = relabel(mixed, id);
    t = (now() - t) / 1e9;
    pack(&g[2], "renumbered along a walk", again);
    for (int round = 0; round < 4; round++) for (int k = 0; k < 3; k++) measure(&g[k], value);     /* they take turns */
    printf("%-26s %9s %8s %11s\n", "numbers of the vertices", "visit", "bytes", "with gaps");
    for (int k = 0; k < 3; k++) printf("%-26s %6.2f ns %8.2f %8.2f ns\n", g[k].name, g[k].visit, g[k].bytes, g[k].decode);
    printf("the renumbering took %.1f s\n", t);
    return 0;
}
