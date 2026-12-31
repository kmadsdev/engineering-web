/* Counts, no times: rings, calls when telling or asking, both ends, late marks, 64 searches together.
   xcrun --sdk macosx cc -O2 -o count count.c && ./count rings    or    ./count meet */
#include "graph.h"
static u64 total(Graph g, u32 start, u32 share, int32_t *ring_of, u32 *line, uint8_t *seen, uint8_t *front) {
    Ring r[64]; u64 sum = 0; int k = search(g, start, share, ring_of, line, seen, front, r);
    for (int i = 0; i < k; i++) sum += r[i].calls;
    return sum;
}
/* One side until the goal is found, or whole rings from both ends. dist: + ring from the start, - (ring + 1) from the goal. */
static u64 between(Graph g, u32 start, u32 goal, int both, int32_t *mark, u32 *lines[2], int *steps) {
    memset(mark, 0, 4ull * g.n); mark[start] = 1; mark[goal] = -1; lines[0][0] = start; lines[1][0] = goal;
    u32 from[2] = { 0, 0 }, to[2] = { 1, 1 }; u64 calls = 0;
    while (from[0] < to[0] && from[1] < to[1]) {
        u64 size[2] = { 0, 0 };
        for (int s = 0; s < 2; s++) for (u32 i = from[s]; i < to[s]; i++) size[s] += g.off[lines[s][i] + 1] - g.off[lines[s][i]];
        int s = both && size[1] < size[0], sign = s ? -1 : 1; u32 end = to[s];
        for (u32 i = from[s]; i < to[s]; i++) { u32 u = lines[s][i];
            for (u32 e = g.off[u]; e < g.off[u + 1]; e++) { u32 v = g.tgt[e]; calls++;
                if (mark[v] * sign < 0) { *steps = abs(mark[u]) + abs(mark[v]) - 1; return calls; }
                if (!mark[v]) { mark[v] = mark[u] + sign; lines[s][end++] = v; } } }
        from[s] = to[s]; to[s] = end;
    }
    *steps = -1; return calls;
}
int main(int argc, char **argv) {
    u32 n = 1000000; int32_t *ring_of = malloc(4ull * n); u32 *line = malloc(4ull * n), *line2 = malloc(4ull * n);
    uint8_t *seen = malloc(n / 8 + 1), *front = malloc(n / 8 + 1); u32 *lines[2] = { line, line2 };
    const char *names[] = { "even town", "", "town with famous people" };
    int meet = argc > 1 && !strcmp(argv[1], "meet");
    if (!meet) for (int kind = EVEN; kind <= FAMOUS; kind += 2) {
        rng = 88172645463325252ull; Graph g = make(kind, n, 16); u32 most = 0, none = 0, start = somebody(g); Ring r[64], a[64];
        for (u32 v = 0; v < n; v++) { u32 d = g.off[v + 1] - g.off[v]; if (d > most) most = d; none += !d; }
        int k = search(g, start, 0, ring_of, line, seen, front, r); assert(search(g, start, 1, ring_of, line, seen, front, a) == k);
        printf("%s: 1,000,000 people, 16,000,000 calls on their lists, longest list %u, empty lists %u\n", names[kind], most, none);
        printf("ring   people  if they tell   with the rule\n"); u64 people = 0, tell = 0, rule = 0;
        for (int i = 0; i < k; i++) { printf("%4d %8u %13llu %10llu %s\n", i, r[i].people, r[i].calls, a[i].calls, a[i].asked ? "ask" : "tell"); people += r[i].people; tell += r[i].calls; rule += a[i].calls; }
        printf(" all %8llu %13llu %10llu, %.1f %% of the calls\n", people, tell, rule, 100.0 * rule / tell);
        u32 shares[] = { 1, 2, 4, 14, 50 }; printf("ask when calls of the ring x s > calls of the rest:");
        for (int i = 0; i < 5; i++) printf("  s = %u: %.1f %%", shares[i], 100.0 * total(g, start, shares[i], ring_of, line, seen, front) / tell);
        printf("\ns = 14 asks in the rings"); k = search(g, start, 14, ring_of, line, seen, front, a); for (int i = 0; i < k; i++) if (a[i].asked) printf(" %d", i);
        u64 queued = 1; u32 *big = malloc(4ull * g.m + 4); u32 head = 0, tail = 1, widest = 1; big[0] = start; memset(seen, 0, n / 8 + 1);
        while (head < tail) { u32 u = big[head++]; if (GET(seen, u)) continue; PUT(seen, u);
            for (u32 e = g.off[u]; e < g.off[u + 1]; e++) if (!GET(seen, g.tgt[e])) { big[tail++] = g.tgt[e]; queued++; if (tail - head > widest) widest = tail - head; } }
        u32 top = 0; for (int i = 0; i + 1 < k; i++) if (r[i].people + r[i + 1].people > top) top = r[i].people + r[i + 1].people;
        printf("\nmarked late: %llu slips in all, up to %u in the queue at once; marked early: %llu in all, at most %u at once\n", queued, widest, people, top);
        u64 *all = calloc(n, 8), *now64 = calloc(n, 8), *next = calloc(n, 8), alone = 0, together = 0; int go = 1;
        for (int i = 0; i < 64; i++) { u32 s = somebody(g); alone += total(g, s, 0, ring_of, line, seen, front); all[s] |= 1ull << i; now64[s] |= 1ull << i; }
        while (go) { go = 0;
            for (u32 u = 0; u < n; u++) if (now64[u]) for (u32 e = g.off[u]; e < g.off[u + 1]; e++) { together++; next[g.tgt[e]] |= now64[u]; }
            for (u32 v = 0; v < n; v++) { next[v] &= ~all[v]; all[v] |= next[v]; if (next[v]) go = 1; now64[v] = next[v]; next[v] = 0; } }
        printf("64 searches: %llu calls one after the other, %llu together, %.1f times fewer\n\n", alone, together, (double)alone / together);
        free(g.off); free(g.tgt); free(big); free(all); free(now64); free(next);
    }
    if (!meet) return 0;
    printf("one search against two that meet, even town, mean of 200 pairs\n  people   one side  both ends  times fewer  steps\n");
    for (u32 size = 1000; size <= n; size *= 10) { rng = 47; Graph g = make(EVEN, size, 16); u64 one = 0, two = 0; double way = 0; int met = 0;
        for (int i = 0; i < 200; i++) { u32 s = somebody(g), t = somebody(g); int x, y; if (s == t) continue; one += between(g, s, t, 0, ring_of, lines, &x); two += between(g, s, t, 1, ring_of, lines, &y); assert(x == y); if (x > 0) { way += x; met++; } }
        printf("%8u %10llu %10llu %12.0f  %5.2f\n", size, one / 200, two / 200, (double)one / two, way / met); free(g.off); free(g.tgt); }
    return 0;
}
