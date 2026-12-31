// Three filters in C. A key is a number; its hash is the finalizer of SplitMix64.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <math.h>

static inline uint64_t mix(uint64_t x) {
    x += 0x9e3779b97f4a7c15u;
    x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9u;
    x = (x ^ (x >> 27)) * 0x94d049bb133111ebu;
    return x ^ (x >> 31);
}
// a hash times m, the upper half: a place from 0 to m - 1 without a division
static inline uint64_t place(uint64_t h, uint64_t m) { return (uint64_t)(((unsigned __int128)h * m) >> 64); }

typedef struct { uint64_t *w, m; int k; } Filter;

static Filter make(uint64_t m, int k) {
    Filter f = {0, m, k};
    if (posix_memalign((void **)&f.w, 128, (m / 512 + 1) * 64)) abort();
    for (uint64_t i = 0; i < (m / 512 + 1) * 8; i++) f.w[i] = 0;
    return f;
}
// plain: k places anywhere, from two hashes
static inline void add(Filter *f, uint64_t key) {
    uint64_t h = mix(key), step = mix(h) | 1;
    for (int i = 0; i < f->k; i++, h += step) { uint64_t p = place(h, f->m); f->w[p >> 6] |= 1ull << (p & 63); }
}
static inline int ask(const Filter *f, uint64_t key) {
    uint64_t h = mix(key), step = mix(h) | 1;
    for (int i = 0; i < f->k; i++, h += step) { uint64_t p = place(h, f->m); if (!(f->w[p >> 6] >> (p & 63) & 1)) return 0; }
    return 1;
}
// blocked: the first hash picks 512 bits, the second gives 9 bits for each place inside (up to 7 places)
static inline void add_block(Filter *f, uint64_t key) {
    uint64_t h = mix(key), g = mix(h), *b = f->w + 8 * place(h, f->m / 512);
    for (int i = 0; i < f->k; i++, g >>= 9) b[g >> 6 & 7] |= 1ull << (g & 63);
}
static inline int ask_block(const Filter *f, uint64_t key) {
    uint64_t h = mix(key), g = mix(h); const uint64_t *b = f->w + 8 * place(h, f->m / 512);
    for (int i = 0; i < f->k; i++, g >>= 9) if (!(b[g >> 6 & 7] >> (g & 63) & 1)) return 0;
    return 1;
}
