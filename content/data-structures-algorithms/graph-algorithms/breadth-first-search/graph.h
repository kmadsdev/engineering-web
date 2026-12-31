/* A graph as offsets and targets, made of random friendships. Used by speed.c and count.c. */
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef uint32_t u32; typedef uint64_t u64;
typedef struct { u32 n, m, *off, *tgt; } Graph;
static u64 rng = 88172645463325252ull;
static u64 rnd(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng * 2685821657736338717ull; }
static inline double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
#define GET(set, v) (set[(v) >> 3] >> ((v) & 7) & 1)
#define PUT(set, v) (set[(v) >> 3] |= (uint8_t)(1 << ((v) & 7)))

enum { EVEN, NEARBY, FAMOUS };                              /* who is friends with whom */
static Graph make(int kind, u32 n, u32 friends) {
    u32 pairs = n / 2 * friends, *a = malloc(4ull * pairs), *b = malloc(4ull * pairs), *name = malloc(4ull * n);
    int bits = 0; while (1u << bits < n) bits++;
    for (u32 v = 0; v < n; v++) name[v] = v;
    for (u32 v = n - 1; v; v--) { u32 w = (u32)((rnd() >> 32) * (v + 1) >> 32), t = name[v]; name[v] = name[w]; name[w] = t; }
    for (u32 e = 0; e < pairs; e++) {
        if (kind == EVEN) { a[e] = (u32)((rnd() >> 32) * n >> 32); b[e] = (u32)((rnd() >> 32) * n >> 32); }
        if (kind == NEARBY) { a[e] = e / (friends / 2); b[e] = (a[e] + 1 + e % (friends / 2)) % n; }
        if (kind == FAMOUS) do {                            /* the generator of the Graph 500 list: 57, 19, 19, 5 % */
            u32 x = 0, y = 0;
            for (int i = 0; i < bits; i++) { u32 r = (u32)((rnd() >> 32) * 100 >> 32); x = x << 1 | (r >= 76); y = y << 1 | ((r >= 57 && r < 76) || r >= 95); }
            a[e] = x < n ? name[x] : n; b[e] = y < n ? name[y] : n;
        } while (a[e] == n || b[e] == n);
    }
    Graph g = { n, 2 * pairs, calloc(n + 2ull, 4), malloc(8ull * pairs) };
    for (u32 e = 0; e < pairs; e++) { g.off[a[e] + 2]++; g.off[b[e] + 2]++; }
    for (u32 v = 2; v < n + 2; v++) g.off[v] += g.off[v - 1];
    for (u32 e = 0; e < pairs; e++) { g.tgt[g.off[a[e] + 1]++] = b[e]; g.tgt[g.off[b[e] + 1]++] = a[e]; }
    free(a); free(b); free(name);
    return g;
}
static u32 somebody(Graph g) { u32 v; do v = (u32)((rnd() >> 32) * g.n >> 32); while (g.off[v] == g.off[v + 1]); return v; }

/* One search, ring by ring. share 0: always tell. Otherwise ask as soon as (calls of the ring) x share > (calls of those who don't know). */
typedef struct { u32 people, asked; u64 calls, told; } Ring;
static inline int search(Graph g, u32 start, u32 share, int32_t *ring_of, u32 *line, uint8_t *seen, uint8_t *front, Ring *out) {
    memset(seen, 0, g.n / 8 + 1); for (u32 v = 0; v < g.n; v++) ring_of[v] = -1;
    PUT(seen, start); ring_of[start] = 0; line[0] = start;
    u32 from = 0, to = 1; u64 left = g.m - (g.off[start + 1] - g.off[start]); int k = 0;
    while (from < to) {
        u64 told = 0, calls = 0; u32 end = to; int ask = 0;
        for (u32 i = from; i < to; i++) told += g.off[line[i] + 1] - g.off[line[i]];
        if (share && told * share > left) {
            ask = 1; memset(front, 0, g.n / 8 + 1);
            for (u32 i = from; i < to; i++) PUT(front, line[i]);
            for (u32 v = 0; v < g.n; v++) if (!GET(seen, v))
                for (u32 e = g.off[v]; e < g.off[v + 1]; e++) { calls++; if (GET(front, g.tgt[e])) { PUT(seen, v); ring_of[v] = k + 1; line[end++] = v; break; } }
        } else for (u32 i = from; i < to; i++) {
            u32 u = line[i]; calls += g.off[u + 1] - g.off[u];
            for (u32 e = g.off[u]; e < g.off[u + 1]; e++) { u32 v = g.tgt[e]; if (!GET(seen, v)) { PUT(seen, v); ring_of[v] = k + 1; line[end++] = v; } }
        }
        out[k++] = (Ring){ to - from, (u32)ask, calls, told };
        for (u32 i = to; i < end; i++) left -= g.off[line[i] + 1] - g.off[line[i]];
        from = to; to = end;
    }
    return k;
}
