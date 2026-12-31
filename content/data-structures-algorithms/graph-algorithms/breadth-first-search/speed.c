/* Times of a search. All rows take turns, the smallest of the rounds counts.
   xcrun --sdk macosx cc -O2 -o speed speed.c && ./speed marks    or    ./speed rings */
#include "graph.h"
static u32 *line; static int32_t *ring_of; static uint8_t *seen, *front; static volatile u64 sink;
/* The same search three times, only the mark differs: 1 bit, 1 byte or the ring number itself (4 bytes) per person. */
#define TELL(name, clear, test, mark) \
static double name(Graph g, u32 start) { double t = now(); clear; u32 to = 1, u = start; line[0] = u; mark; ring_of[u] = 0; \
    for (u32 i = 0; i < to; i++) { u32 w = line[i]; int32_t next = ring_of[w] + 1; \
        for (u32 e = g.off[w]; e < g.off[w + 1]; e++) { u = g.tgt[e]; if (test) { mark; ring_of[u] = next; line[to++] = u; } } } \
    t = now() - t; sink += to; return t; }
TELL(bits, memset(seen, 0, g.n / 8 + 1), !GET(seen, u), PUT(seen, u))
TELL(bytes, memset(seen, 0, g.n), !seen[u], seen[u] = 1)
TELL(numbers, memset(ring_of, 255, 4ull * g.n), ring_of[u] < 0, (void)0)
/* Control: the same lists and random marks, but the people are read in the order of their numbers, so no list has to be jumped to. */
static double in_order(Graph g) { double t = now(); memset(seen, 0, g.n); u32 to = 0;
    for (u32 w = 0; w < g.n; w++) for (u32 e = g.off[w]; e < g.off[w + 1]; e++) { u32 u = g.tgt[e]; if (!seen[u]) { seen[u] = 1; ring_of[u] = 1; line[to++] = u; } }
    t = now() - t; sink += to; return t; }
static double least(double a, double b) { return a < b ? a : b; }
static void room(u32 n) { line = malloc(4ull * n); ring_of = malloc(4ull * n); seen = malloc(n); front = malloc(n / 8 + 1); }

static void marks(void) {
    u32 sizes[] = { 10000, 100000, 1000000, 4000000, 1000000 }; room(4000000);
    printf("   people  friends are   1 bit  1 byte  4 bytes   1 byte, lists in order\n");
    for (int s = 0; s < 5; s++) {
        Graph g = make(s == 4 ? NEARBY : EVEN, sizes[s], 16); u32 start = somebody(g); double best[4] = { 1e18, 1e18, 1e18, 1e18 };
        int rounds = sizes[s] < 1000000 ? 40 : sizes[s] == 1000000 ? 9 : 4;
        for (int r = 0; r < rounds; r++) { best[0] = least(best[0], bits(g, start)); best[1] = least(best[1], bytes(g, start)); best[2] = least(best[2], numbers(g, start)); best[3] = least(best[3], in_order(g)); }
        printf("%9u  %-11s %6.2f  %6.2f  %7.2f  %22.2f\n", g.n, s == 4 ? "next door" : "anywhere", best[0] / g.m, best[1] / g.m, best[2] / g.m, best[3] / g.m);
        free(g.off); free(g.tgt);
    }
    printf("all in ns per check\n");
}
static void rings(void) {
    u32 n = 1000000; room(n); Ring out[64]; u64 *all = malloc(8ull * n), *here = malloc(8ull * n), *next = malloc(8ull * n); const char *names[] = { "even", "", "famous" };
    u32 *slips = malloc(4ull * 16000001);
    printf("town      always tell   rule s = 1   rule s = 14   marked late   64 searches together\n");
    for (int kind = EVEN; kind <= FAMOUS; kind += 2) {
        rng = 88172645463325252ull; Graph g = make(kind, n, 16); u32 start = somebody(g); u32 share[] = { 0, 1, 14 }; double best[5] = { 1e18, 1e18, 1e18, 1e18, 1e18 };
        for (int r = 0; r < 7; r++) {
            for (int i = 0; i < 3; i++) { double t = now(); sink += search(g, start, share[i], ring_of, line, seen, front, out); best[i] = least(best[i], now() - t); }
            double t = now(); u32 head = 0, tail = 1, found = 0; slips[0] = start; memset(seen, 0, n / 8 + 1);
            while (head < tail) { u32 u = slips[head++]; if (GET(seen, u)) continue; PUT(seen, u); found++;
                for (u32 e = g.off[u]; e < g.off[u + 1]; e++) if (!GET(seen, g.tgt[e])) slips[tail++] = g.tgt[e]; }
            best[3] = least(best[3], now() - t); sink += found;
        }
        for (int r = 0; r < 2; r++) {
            memset(all, 0, 8ull * n); memset(here, 0, 8ull * n); memset(next, 0, 8ull * n); rng = 47;
            for (int i = 0; i < 64; i++) { u32 s = somebody(g); all[s] |= 1ull << i; here[s] |= 1ull << i; }
            double t = now(); int go = 1;
            while (go) { go = 0;
                for (u32 u = 0; u < n; u++) if (here[u]) for (u32 e = g.off[u]; e < g.off[u + 1]; e++) next[g.tgt[e]] |= here[u];
                for (u32 v = 0; v < n; v++) { next[v] &= ~all[v]; all[v] |= next[v]; if (next[v]) go = 1; here[v] = next[v]; next[v] = 0; } }
            best[4] = least(best[4], now() - t);
        }
        printf("%-7s", names[kind]); for (int i = 0; i < 5; i++) printf("  %8.1f ms", best[i] / 1e6);
        printf("  = %.1f ms each\n", best[4] / 64e6); free(g.off); free(g.tgt);
    }
}
int main(int argc, char **argv) { if (argc > 1 && !strcmp(argv[1], "marks")) marks(); else rings(); return 0; }
