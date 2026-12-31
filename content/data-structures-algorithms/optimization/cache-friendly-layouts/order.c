/* The same bytes in another order. python3 measure.py order stride | walk | ways */
#include "common.h"
#define BYTES (256u << 20)
#define LINE 128
static int32_t *a;
__attribute__((noinline)) static int64_t step_by(size_t s) { int32_t c = 0; SCALAR for (size_t i = 0; i < BYTES / 4; i += s) c += a[i]; return c; }

typedef struct Node { struct Node *next; int64_t value; char rest[LINE - 16]; } Node;
static Node *node; static uint32_t N = BYTES / LINE;
__attribute__((noinline)) static int64_t follow(Node *p, uint32_t n) { int64_t s = 0; while (n--) { s += p->value; p = p->next; } return s; }
__attribute__((noinline)) static int64_t by_list(uint32_t *o, uint32_t n) { int64_t s = 0; SCALAR for (uint32_t i = 0; i < n; i++) s += node[o[i]].value; return s; }
__attribute__((noinline)) static int64_t by_list_ahead(uint32_t *o, uint32_t n) {
    int64_t s = 0;
    SCALAR for (uint32_t i = 0; i < n; i++) { __builtin_prefetch(&node[o[i + 32]]); s += node[o[i]].value; }
    return s;
}
static void chain(uint32_t *o) { for (uint32_t i = 0; i < N; i++) node[o[i]].next = &node[o[(i + 1) % N]]; }

int main(int argc, char **argv) {
    double start = now(); int rounds = 0;
    if (argc > 1 && !strcmp(argv[1], "stride")) {
        a = room(BYTES); double t[9] = {0};
        for (; now() - start < 9e9; rounds++) for (int k = 0; k < 9; k++) { size_t s = (size_t)1 << k; double b = now(); sink = step_by(s); keep(&t[k], (now() - b) / (BYTES / 4 / s)); }
        printf("one number every S bytes of 256 MiB, smallest of %d rounds\n%8s %14s %14s\n", rounds, "S", "ns per number", "GB/s of lines");
        for (int k = 0; k < 9; k++) { double lines = (4 << k) < LINE ? (4 << k) : LINE; printf("%8d %14.2f %14.1f\n", 4 << k, t[k], lines / t[k]); }
    } else if (argc > 1 && !strcmp(argv[1], "ways")) {
        enum { K = 12 }; static const int W[K] = {1, 4, 8, 9, 10, 16, 64, 128, 256, 512, 1024, 2048}; double t[3][K] = {{0}};
        char *base = room(40u << 20);
        for (; now() - start < 8e9; rounds++) for (int d = 0; d < 3; d++) for (int k = 0; k < K; k++) {
            size_t step = d == 0 ? 16384 : d == 1 ? 16384 + 128 : 128;     /* two controls: other sets, and other sets on few pages */
            for (int i = 0; i < W[k]; i++) ((Node *)(base + i * step))->next = (Node *)(base + (i + 1) % W[k] * step);
            Node *p = (Node *)base; for (int i = 0; i < 1000; i++) p = p->next;
            double b = now(); for (int i = 0; i < 100000; i++) p = p->next;
            keep(&t[d][k], (now() - b) / 100000); sink = (int64_t)p;
        }
        printf("going round over k lines, each address read from the line before, smallest of %d rounds\n%6s %20s %20s %20s\n", rounds, "k", "16,384 bytes apart", "16,512 bytes apart", "128 bytes apart");
        for (int k = 0; k < K; k++) printf("%6d %17.1f ns %17.1f ns %17.1f ns\n", W[k], t[0][k], t[1][k], t[2][k]);
    } else {
        node = room(BYTES); double t[7] = {0}; uint32_t few = 200000, per = 16384 / LINE;
        uint32_t *line = malloc((N + 64) * 4), *inpage = malloc((N + 64) * 4), *all = malloc((N + 64) * 4), *r = shuffled(N);
        for (uint32_t i = 0; i < N; i++) line[i] = inpage[i] = i, all[i] = r[i];
        for (uint32_t p = 0; p < N; p += per) for (uint32_t i = per - 1; i > 0; i--) { uint32_t j = dice() % (i + 1), x = inpage[p + i]; inpage[p + i] = inpage[p + j]; inpage[p + j] = x; }
        for (int k = 0; k < 64; k++) line[N + k] = inpage[N + k] = all[N + k] = 0;
        uint32_t *o[3] = {line, inpage, all};
        for (; now() - start < 11e9; rounds++) {
            for (int k = 0; k < 3; k++) { chain(o[k]); empty_desk(); double b = now(); sink = follow(&node[o[k][0]], few); keep(&t[k], (now() - b) / few); }
            for (uint32_t i = 0; i < N; i++) node[i].next = &node[(i + 8) % N];     /* the control for the steps of 1,024 bytes */
            empty_desk(); double b = now(); sink = follow(node, few); keep(&t[6], (now() - b) / few);
            empty_desk(); b = now(); sink = by_list(line, few); keep(&t[3], (now() - b) / few);
            empty_desk(); b = now(); sink = by_list(all, few); keep(&t[4], (now() - b) / few);
            empty_desk(); b = now(); sink = by_list_ahead(all, few); keep(&t[5], (now() - b) / few);
        }
        static const char *name[6] = {"links, in order", "links, shuffled inside each page", "links, shuffled everywhere", "numbers, in order", "numbers, shuffled", "numbers, shuffled, fetched ahead"};
        printf("200,000 of 2,097,152 nodes of 128 bytes, ns per node, smallest of %d rounds\n", rounds);
        printf("%-36s %7.1f\n", "links, to every eighth line", t[6]);
        for (int k = 0; k < 6; k++) printf("%-36s %7.1f\n", name[k], t[k]);
    }
    printf("clock %.2f GHz\n", clock_ghz());
}
