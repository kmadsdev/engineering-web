/* Five ways to find the longest matching prefix, on the same table and the same questions. Built and started by fulltable.py. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define NONE 0xffffffffu
typedef struct { uint32_t net, len; } Route;
static Route *R; static uint32_t N;
static uint32_t mask(uint32_t len) { return len ? 0xffffffffu << (32 - len) : 0; }
static uint64_t seed = 88172645463325252ull, reads, asked;
static uint32_t rnd(void) { seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17; return seed >> 16; }

/* 1. a list: look at every route, keep the longest that fits */
static uint32_t list_find(uint32_t a) {
    uint32_t best = NONE; int len = -1;
    for (uint32_t i = 0; i < N; i++) if (((a ^ R[i].net) & mask(R[i].len)) == 0 && (int)R[i].len > len) { best = i; len = R[i].len; }
    return best;
}
/* 2. a hash table, asked once per prefix length, longest first */
static uint32_t *H, hbits, lens[33], nlens;
static uint32_t slot(uint32_t net, uint32_t len) { return (uint32_t)(((uint64_t)net * 64 + len) * 0x9e3779b97f4a7c15ull >> (64 - hbits)); }
static size_t hash_build(void) {
    for (hbits = 4; (1u << hbits) < 2 * N; hbits++) {}
    free(H); H = malloc(4ull << hbits); memset(H, 255, 4ull << hbits);
    char has[33] = {0};
    for (uint32_t i = 0; i < N; i++) { uint32_t s = slot(R[i].net, R[i].len); while (H[s] != NONE) s = (s + 1) & ((1u << hbits) - 1); H[s] = i; has[R[i].len] = 1; }
    nlens = 0; for (int l = 32; l >= 0; l--) if (has[l]) lens[nlens++] = l;
    return (4ull << hbits) + 8ull * N;
}
static uint32_t hash_find(uint32_t a) {
    for (uint32_t k = 0; k < nlens; k++) {
        uint32_t net = a & mask(lens[k]), s = slot(net, lens[k]); asked++;
        for (; H[s] != NONE; s = (s + 1) & ((1u << hbits) - 1)) if (R[H[s]].net == net && R[H[s]].len == lens[k]) return H[s];
    }
    return NONE;
}
/* 3. a binary trie: one node per bit */
typedef struct { uint32_t child[2], route; } Bit;
static Bit *B; static uint32_t nb;
static size_t bit_build(int shuffled) {
    uint32_t *order = malloc(4ull * N);
    for (uint32_t i = 0; i < N; i++) { uint32_t j = shuffled ? rnd() % (i + 1) : i; order[i] = order[j]; order[j] = i; }
    size_t cap = 1024; free(B); B = malloc(cap * sizeof *B); nb = 1; B[0] = (Bit){{0, 0}, NONE};
    for (uint32_t k = 0; k < N; k++) {
        uint32_t n = 0, i = order[k];
        for (uint32_t d = 0; d < R[i].len; d++) {
            uint32_t b = R[i].net >> (31 - d) & 1;
            if (!B[n].child[b]) { if (nb == cap) B = realloc(B, (cap *= 2) * sizeof *B); B[nb] = (Bit){{0, 0}, NONE}; B[n].child[b] = nb++; }
            n = B[n].child[b];
        }
        B[n].route = i;
    }
    free(order);
    return (size_t)nb * sizeof *B;
}
static uint32_t bit_find(uint32_t a) {
    uint32_t n = 0, best = B[0].route;
    for (int d = 31; d >= 0; d--) { n = B[n].child[a >> d & 1]; if (!n) break; if (B[n].route != NONE) best = B[n].route; }
    return best;
}
/* 4. a trie as in Linux: skipped bits, wide nodes, the same structs, the same fill rule and the same walk as net/ipv4/fib_trie.c */
typedef struct Alias { struct Alias *next; void *prev, *info; uint8_t dscp, type, state, slen; uint32_t tb, route; uint64_t rcu[2]; } Alias;
typedef struct Node { uint64_t rcu[2]; uint32_t empty, full; struct Node *parent; uint32_t key; uint8_t pos, bits, slen; struct Node *child[]; } Node;
_Static_assert(sizeof(Alias) == 56 && sizeof(Node) == 40, "sizes of Linux 6.18 on a 64-bit machine");
static Node *top; static uint32_t *K, nk, leaves, tnodes, depths[40], widest; static size_t slots;
static uint32_t kids(uint32_t lo, uint32_t hi, int pos) { uint32_t c = 1; for (uint32_t i = lo + 1; i < hi; i++) c += R[K[i]].net >> pos != R[K[i - 1]].net >> pos; return c; }
static Node *lc_make(uint32_t lo, uint32_t hi, int root, int depth) {
    uint32_t key = R[K[lo]].net; Node *n;
    if (hi - lo == 1) {                                           /* a leaf: one address with all its prefixes, longest first */
        n = calloc(1, sizeof *n + 8); n->key = key; leaves++; depths[depth]++;
        for (uint32_t i = K[lo]; i < K[hi]; i++) { Alias *a = calloc(1, sizeof *a); a->slen = 32 - R[i].len; a->route = i; a->next = (Alias *)n->child[0]; n->child[0] = (Node *)a; if (a->slen > n->slen) n->slen = a->slen; n->empty++; n->full = i; }
        return n;                                                 /* n->empty: how many prefixes, n->full: the longest one, for the walk without records */
    }
    int pos = 31 - __builtin_clz(key ^ R[K[hi - 1]].net), bits = 1;
    while (pos > 0 && (uint64_t)kids(lo, hi, pos - 1) * 100 >= (root ? 30ull : 50ull) << (bits + 1)) { pos--; bits++; }
    n = calloc(1, sizeof *n + (8ull << bits)); tnodes++; slots += 1ull << bits; if ((uint32_t)bits > widest) widest = bits;
    n->pos = pos; n->bits = bits; n->slen = pos; n->key = pos + bits > 31 ? 0 : key >> (pos + bits) << (pos + bits);
    for (uint32_t i = lo, j; i < hi; i = j) {
        for (j = i + 1; j < hi && R[K[j]].net >> pos == R[K[i]].net >> pos; j++) {}
        Node *c = lc_make(i, j, 0, depth + 1); c->parent = n; n->child[(R[K[i]].net ^ n->key) >> pos] = c; if (c->slen > n->slen) n->slen = c->slen;
    }
    return n;
}
static size_t lc_build(void) {
    free(K); K = malloc(4ull * (N + 1)); nk = leaves = tnodes = widest = 0; slots = 0; memset(depths, 0, sizeof depths);
    for (uint32_t i = 0; i < N; i++) if (!i || R[i].net != R[i - 1].net) K[nk++] = i;
    K[nk] = N; top = calloc(1, sizeof *top + 8); top->pos = 32; top->child[0] = lc_make(0, nk, 1, 0); top->child[0]->parent = top;
    return 48ull * leaves + 40ull * tnodes + 8 * slots;
}
static inline __attribute__((always_inline)) uint32_t lc_walk(uint32_t key, int record) {
    Node *pn = top, *n = top->child[0], **cptr; uint64_t cindex = 0, index;
    for (;;) {                                                    /* step 1: down, by the bits of the address */
        reads++; index = (uint64_t)(key ^ n->key) >> n->pos;
        if (index >= 1ull << n->bits) break;                      /* a skipped bit differs */
        if (!n->bits) goto found;
        if (n->slen > n->pos) { pn = n; cindex = index; }
        n = n->child[index]; if (!n) goto back;
    }
    for (;;) {                                                    /* step 2: back up, one 1 bit less each time */
        cptr = n->child;
        if (((key ^ n->key) & (n->key | -n->key)) || n->slen == n->pos) goto back;
        if (!n->bits) break;
        while (!(n = *cptr)) {
        back:
            while (!cindex) { uint32_t k = pn->key; if (pn == top) return NONE; pn = pn->parent; cindex = pn == top ? 0 : (uint64_t)(k ^ pn->key) >> pn->pos; }
            cindex &= cindex - 1; cptr = &pn->child[cindex]; reads++;
        }
    }
found:
    index = key ^ n->key;
    if (!record && n->empty == 1) { if (index < 1ull << n->slen) return n->full; goto back; }
    for (Alias *a = (Alias *)n->child[0]; a; a = a->next) if (index < 1ull << a->slen) return a->route;
    goto back;
}
static uint32_t lc_find(uint32_t key) { return lc_walk(key, 0); }                  /* returns the number of the route, as the others do */
static uint32_t lc_kernel(uint32_t key) { return lc_walk(key, 1); }                /* reads the record of the route too, as Linux does */
/* 5. DIR-24-8: the first 24 bits are the index, the rare longer prefixes have small second tables */
static uint32_t *T24, *T8, n8;
static size_t dir_build(void) {
    if (!T24) T24 = malloc(4ull << 24);
    memset(T24, 255, 4ull << 24); free(T8); T8 = malloc(4ull * 256 * 65536); n8 = 0;
    for (uint32_t len = 0; len <= 32; len++) for (uint32_t i = 0; i < N; i++) if (R[i].len == len) {
        if (len <= 24) { for (uint32_t k = 0; k < 1u << (24 - len); k++) T24[(R[i].net >> 8) + k] = i; continue; }
        uint32_t *e = &T24[R[i].net >> 8];
        if (*e == NONE || !(*e >> 31)) { for (int k = 0; k < 256; k++) T8[n8 * 256 + k] = *e; *e = 1u << 31 | n8++; }
        for (uint32_t k = 0; k < 1u << (32 - len); k++) T8[(*e & 0x7fffffff) * 256 + (R[i].net & 255) + k] = i;
    }
    return (4ull << 24) + 1024ull * n8;
}
static uint32_t dir_find(uint32_t a) { uint32_t e = T24[a >> 8]; return e >> 31 && e != NONE ? T8[(e & 0x7fffffff) * 256 + (a & 255)] : e; }

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static uint32_t *Q; static volatile uint32_t sink;
#define TIME(find, count, chained) ({ double best = 1e18; for (int run = 0; run < 3; run++) { double t = now(); uint32_t r = 0; \
    for (uint32_t i = 0; i < (count); i++) { if (chained) { __asm__("eor %w0, %w0, %w0" : "+r"(r)); r = find(Q[i] ^ r); } else r += find(Q[i]); } \
    sink = r; t = (now() - t) / (count); if (t < best) best = t; } best; })
static void ask(uint32_t count, uint32_t different) {             /* a random route, then a random address in it */
    for (uint32_t i = 0; i < count; i++) if (i < different) { Route r = R[rnd() % N]; Q[i] = r.net | (rnd() & ~mask(r.len)); } else Q[i] = Q[rnd() % different];
}
int main(int argc, char **argv) {
    FILE *f = fopen(argv[1], "rb"); fseek(f, 0, SEEK_END); uint32_t all = ftell(f) / 8; rewind(f);
    Route *A = malloc(8ull * all); R = malloc(8ull * all); if (fread(A, 8, all, f) != all) return 1;
    enum { M = 1000000 }; Q = malloc(4ull * M); uint32_t sizes[] = {1000, 10000, 100000, all};
    printf("time per lookup in ns, each question waits for the answer before\n%9s %11s %11s %11s %11s %11s\n", "routes", "list", "hash", "binary trie", "LC-trie", "DIR-24-8");
    size_t m[5];
    for (int s = 0; s < 4; s++) {
        uint32_t want = sizes[s]; N = 0;                          /* an even sample of the real table */
        for (uint32_t i = 0; i < all && N < want; i++) if (rnd() % (all - i) < want - N) R[N++] = A[i];
        m[0] = 8ull * N; m[1] = hash_build(); m[2] = bit_build(0); m[3] = lc_build(); m[4] = dir_build();
        ask(M, M);
        for (uint32_t i = 0; i < M; i++) { uint32_t r = dir_find(Q[i]); if (hash_find(Q[i]) != r || bit_find(Q[i]) != r || lc_find(Q[i]) != r || lc_kernel(Q[i]) != r || (i < 200 && list_find(Q[i]) != r)) { printf("WRONG at %08x\n", Q[i]); return 1; } }
        uint32_t few = N > 100000 ? 100 : 1000;
        printf("%9u %11.0f %11.1f %11.1f %11.1f %11.1f\n", N, TIME(list_find, few, 1), TIME(hash_find, M, 1), TIME(bit_find, M, 1), TIME(lc_find, M, 1), TIME(dir_find, M, 1));
    }
    printf("\nall %u routes\n%-34s %11s %11s %11s %11s %11s\n", N, "", "list", "hash", "binary trie", "LC-trie", "DIR-24-8");
    printf("%-34s %11.1f %11.1f %11.1f %11.1f %11.1f\n", "memory, MB", m[0] / 1e6, m[1] / 1e6, m[2] / 1e6, m[3] / 1e6, m[4] / 1e6);
    printf("%-34s %11s %11.1f %11.1f %11.1f %11.1f\n", "ns, questions independent", "", TIME(hash_find, M, 0), TIME(bit_find, M, 0), TIME(lc_find, M, 0), TIME(dir_find, M, 0));
    reads = asked = 0; for (uint32_t i = 0; i < M; i++) { sink = lc_find(Q[i]); sink = hash_find(Q[i]); }
    double per = reads / (double)M, lengths = asked / (double)M;
    bit_build(1);
    printf("%-34s %11s %11s %11.1f\n", "ns, routes arrived in random order", "", "", TIME(bit_find, M, 1));
    bit_build(0);
    printf("%-34s %11s %11s %11s %11.1f\n", "ns, route record read too", "", "", "", TIME(lc_kernel, M, 1));
    ask(M, 1000);
    printf("%-34s %11s %11.1f %11.1f %11.1f %11.1f\n", "ns, only 1,000 addresses, waiting", "", TIME(hash_find, M, 1), TIME(bit_find, M, 1), TIME(lc_find, M, 1), TIME(dir_find, M, 1));
    printf("%-34s %11s %11s %11s %11.1f\n", "ns, 1,000 addresses, record too", "", "", "", TIME(lc_kernel, M, 1));
    double sum = 0; uint32_t max = 0; for (uint32_t d = 0; d < 40; d++) { sum += (double)d * depths[d]; if (depths[d]) max = d; }
    printf("\nLC-trie: %u leaves, %u inner nodes, %zu child pointers, widest node %u bits\n", leaves, tnodes, slots, widest);
    printf("         depth of a leaf %.2f on average, %u at most, %.2f nodes read per lookup\n", sum / leaves, max, per);
    printf("         48 x %u + 40 x %u + 8 x %zu = %.1f MB, with the kernel's records of 56 bytes %.1f MB = %.0f bytes per route\n", leaves, tnodes, slots, m[3] / 1e6, (m[3] + 56.0 * N) / 1e6, (m[3] + 56.0 * N) / N);
    printf("hash: %.2f of %u lengths asked per lookup. Binary trie: %u nodes of 12 bytes. DIR-24-8: %u second tables\n", lengths, nlens, nb, n8);
    return 0;
}
