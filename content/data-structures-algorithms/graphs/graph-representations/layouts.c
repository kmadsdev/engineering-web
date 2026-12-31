/* The same graph in six layouts, and the same four questions to each. Started by layouts.py. ./layouts N M */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef uint32_t u32; typedef uint64_t u64;
typedef struct node { struct node *next; u32 v; } node;                 /* linked list: 16 bytes */
typedef struct { u32 *p; u32 used, size; } vec;                         /* growing array: 16 bytes per vertex */
static u32 n, m, *src, *dst;                                            /* edge list, in random order */
static u32 *off, *tgt;                                                  /* tight strip */
static u32 *start, *used, *size, *loose; static u64 loose_end;          /* strip with room */
static node **head; static vec *vecs; static u64 *bits; static u32 words;
static double moving, counting;                                         /* the two parts of an insert into the tight strip */
static u64 rng = 88172645463325252ULL;
static u64 rnd(void) { rng ^= rng << 13; rng ^= rng >> 7; rng ^= rng << 17; return rng; }
static u32 pick(void) { return (u32)(((rnd() >> 32) * n) >> 32); }
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static void *get(u64 bytes) { void *p = calloc(1, bytes); if (!p) exit(1); return p; }

enum { MATRIX, PAIRS, LINKED, ARRAYS, ROOM, STRIP, KINDS };
static const char *name[] = {"bit matrix", "edge list", "linked lists", "array per vertex", "strip with room", "strip (CSR)"};

static u64 row_sum(int k, u32 u) {                                      /* question 1: the neighbors of u, added up */
    u64 s = 0;
    if (k == MATRIX) { for (u32 w = 0; w < words; w++) for (u64 b = bits[(u64)u * words + w]; b; b &= b - 1) s += w * 64 + (u32)__builtin_ctzll(b); }
    if (k == PAIRS)  { for (u32 e = 0; e < m; e++) if (src[e] == u) s += dst[e]; }
    if (k == LINKED) { for (node *p = head[u]; p; p = p->next) s += p->v; }
    if (k == ARRAYS) { for (u32 i = 0; i < vecs[u].used; i++) s += vecs[u].p[i]; }
    if (k == ROOM)   { for (u32 i = start[u], e = i + used[u]; i < e; i++) s += loose[i]; }
    if (k == STRIP)  { for (u32 i = off[u], e = off[u + 1]; i < e; i++) s += tgt[i]; }
    return s;
}
static int has(int k, u32 u, u32 v) {                                   /* question 2: is there an edge u -> v? */
    if (k == MATRIX) return bits[(u64)u * words + v / 64] >> (v % 64) & 1;
    if (k == PAIRS)  { for (u32 e = 0; e < m; e++) if (src[e] == u && dst[e] == v) return 1; return 0; }
    if (k == LINKED) { for (node *p = head[u]; p; p = p->next) if (p->v == v) return 1; return 0; }
    if (k == ARRAYS) { for (u32 i = 0; i < vecs[u].used; i++) if (vecs[u].p[i] == v) return 1; return 0; }
    if (k == ROOM)   { for (u32 i = start[u], e = i + used[u]; i < e; i++) if (loose[i] == v) return 1; return 0; }
    for (u32 i = off[u], e = off[u + 1]; i < e; i++) if (tgt[i] == v) return 1;
    return 0;
}
static u64 all(int k) {                                                 /* question 3: every edge once */
    u64 s = 0;
    if (k == PAIRS) { for (u32 e = 0; e < m; e++) s += dst[e]; return s; }
    for (u32 u = 0; u < n; u++) s += row_sum(k, u);
    return s;
}
static void add(int k, u32 u, u32 v) {                                  /* question 4: a new edge */
    if (k == MATRIX) bits[(u64)u * words + v / 64] |= 1ULL << (v % 64);
    if (k == PAIRS)  { src[m] = u; dst[m] = v; m++; }
    if (k == LINKED) { node *p = malloc(sizeof *p); p->v = v; p->next = head[u]; head[u] = p; }
    if (k == ARRAYS) { vec *x = &vecs[u]; if (x->used == x->size) { x->size = x->size ? 2 * x->size : 4; x->p = realloc(x->p, 4ULL * x->size); } x->p[x->used++] = v; }
    if (k == ROOM) {
        if (used[u] == size[u]) { size[u] = 2 * size[u] + 1; memcpy(loose + loose_end, loose + start[u], 4ULL * used[u]); start[u] = (u32)loose_end; loose_end += size[u]; }
        loose[start[u] + used[u]++] = v;
    }
    if (k == STRIP) {
        u32 at = off[u + 1]; double t = now();
        memmove(tgt + at + 1, tgt + at, 4ULL * (off[n] - at)); tgt[at] = v; double t2 = now(); moving += t2 - t;
        for (u32 w = u + 1; w <= n; w++) off[w]++;
        counting += now() - t2;
    }
}
static double build(int k) {                                            /* from the edge list, best of the runs in layouts.py */
    double t = now();
    if (k == MATRIX) for (u32 e = 0; e < m; e++) add(k, src[e], dst[e]);
    if (k == LINKED || k == ARRAYS) for (u32 e = 0; e < m; e++) add(k, src[e], dst[e]);
    if (k == STRIP) {
        for (u32 e = 0; e < m; e++) off[src[e] + 1]++;
        for (u32 u = 0; u < n; u++) off[u + 1] += off[u];
        u32 *free_ = get(4ULL * n); memcpy(free_, off, 4ULL * n);
        for (u32 e = 0; e < m; e++) tgt[free_[src[e]]++] = dst[e];
        free(free_);
    }
    if (k == ROOM) for (u32 u = 0; u < n; u++) {                       /* from the tight strip: a quarter more room, at least 1 */
        used[u] = off[u + 1] - off[u]; size[u] = used[u] + used[u] / 4 + 1; start[u] = (u32)loose_end;
        memcpy(loose + loose_end, tgt + off[u], 4ULL * used[u]); loose_end += size[u];
    }
    return (now() - t) / m;
}
int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "layouts N M\n"); return 2; }
    n = (u32)atoi(argv[1]); m = (u32)atoi(argv[2]); words = (n + 63) / 64;
    u32 extra = 1000000, edges = m;
    src = get(4ULL * (m + extra)); dst = get(4ULL * (m + extra)); off = get(4ULL * (n + 1)); tgt = get(4ULL * (m + extra));
    start = get(4ULL * n); used = get(4ULL * n); size = get(4ULL * n); loose = get(4ULL * (2ULL * m + 8ULL * extra + n));
    head = get(8ULL * n); vecs = get(sizeof(vec) * n);
    int matrix = n <= 100000; if (matrix) bits = get(8ULL * words * n);
    for (u32 e = 0; e < m; e++) {                                      /* simple graph: the matrix can't hold an edge twice */
        do { src[e] = pick(); dst[e] = pick(); } while (matrix && (bits[(u64)src[e] * words + dst[e] / 64] >> (dst[e] % 64) & 1));
        if (matrix) add(MATRIX, src[e], dst[e]);
    }
    if (matrix) memset(bits, 0, 8ULL * words * n);
    double made[KINDS] = {0};
    int order[KINDS] = {MATRIX, PAIRS, LINKED, ARRAYS, STRIP, ROOM};
    for (int i = 0; i < KINDS; i++) if (order[i] != MATRIX || matrix) made[order[i]] = build(order[i]);
    made[ROOM] += made[STRIP];                                         /* it's filled from the finished strip */
    u64 cap = 0, right = all(STRIP), sink = 0; for (u32 u = 0; u < n; u++) cap += vecs[u].size;
    double bytes[KINDS] = {8.0 * words * n, 8.0 * m, 8.0 * n + 16.0 * m, 16.0 * n + 4.0 * cap, 12.0 * n + 4.0 * loose_end, 4.0 * (n + 1) + 4.0 * m};
    double t0 = now();                                                 /* the reverse graph, in the same two passes */
    u32 *roff = get(4ULL * (n + 1)), *rtgt = get(4ULL * m), *mark = get(4ULL * n);
    for (u32 e = 0; e < m; e++) roff[dst[e] + 1]++;
    for (u32 u = 0; u < n; u++) roff[u + 1] += roff[u];
    memcpy(mark, roff, 4ULL * n);
    for (u32 e = 0; e < m; e++) rtgt[mark[dst[e]]++] = src[e];
    double rbuild = now() - t0, scan = 1e18, row = 1e18;
    for (int round = 0; round < 3; round++) {                          /* who points to v? */
        u32 v = pick(); u64 a = 0, b = 0;
        double t = now(); for (u32 u = 0; u < n; u++) for (u32 i = off[u], e = off[u + 1]; i < e; i++) if (tgt[i] == v) a += u;
        t = now() - t; if (t < scan) scan = t;
        for (u32 i = roff[v]; i < roff[v + 1]; i++) b += rtgt[i];
        if (a != b) { printf("the reverse graph gives another answer\n"); return 1; }
        t = now(); for (u32 q = 0; q < 50000; q++) { b = 0; for (u32 i = roff[v], e = roff[v + 1]; i < e; i++) b += rtgt[i]; v = (u32)(((rnd() >> 32) + (b & 1)) % n); sink += b; }
        t = (now() - t) / 50000; if (t < row) row = t;
    }
    printf("%d %.0f %.1f %.0f\n", KINDS + 1, scan, row, rbuild);
    double best[KINDS][4]; for (int k = 0; k < KINDS; k++) for (int i = 0; i < 4; i++) best[k][i] = 1e18;
    for (int round = 0; round < (m > 1000000 ? 3 : 20); round++) for (int k = 0; k < KINDS; k++) {     /* the layouts take turns */
        if (k == MATRIX && !matrix) continue;
        double t = now(); u64 s = all(k); t = (now() - t) / m; if (t < best[k][0]) best[k][0] = t;
        if (s != right) { printf("%s gives another sum\n", name[k]); return 1; }
        u32 q = k == PAIRS ? (m > 1000000 ? 5 : 200) : 50000, u = pick();
        t = now(); for (u32 i = 0; i < q; i++) { s = row_sum(k, u); u = (u32)((((rnd() >> 32) + (s & 1)) % n)); sink += s; } t = (now() - t) / q; if (t < best[k][1]) best[k][1] = t;
        u = 0; u32 yes = 0;
        t = now(); for (u32 i = 0; i < q; i++) { u32 r = (u32)has(k, u, (u32)(rnd() % n)); yes += r; u = (u32)(((rnd() >> 32) + r) % n); } t = (now() - t) / q; if (t < best[k][2]) best[k][2] = t;
        sink += yes;
    }
    for (int k = 0; k < KINDS; k++) {                                  /* new edges come last, because they change the graph */
        if (k == MATRIX && !matrix) continue;
        u32 a = k == STRIP ? 1000 : 100000;
        double t = now(); for (u32 i = 0; i < a; i++) add(k, pick(), pick()); best[k][3] = (now() - t) / a;
        if (k == STRIP) printf("%d %.1f %.1f\n", KINDS, moving / a, counting / a);
        if (k == PAIRS) m = edges;
        printf("%d %.2f %.2f %.3f %.1f %.1f %.1f\n", k, bytes[k] / edges, made[k], best[k][0], best[k][1], best[k][2], best[k][3]);
    }
    fprintf(stderr, "%llu\n", (unsigned long long)sink);
    return 0;
}
