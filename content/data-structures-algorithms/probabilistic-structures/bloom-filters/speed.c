// Times questions to filters of 100 million keys. Run it with: python3 speed.py [count]
#include <time.h>
#include "filter.h"
#define KEYS 100000000ull
#define ASKED 1000000ull
#define TURN 200000ull                       // questions per turn, so that all rows see the same moments
#define TURNS 25
#define STRANGER 1000000000ull               // the numbers of the strangers start here

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static volatile uint64_t zero = 0; static uint64_t sink;

#define TIME(call, first, range) ({ uint64_t yes = 0; double t = now(); \
    for (uint64_t q = 0; q < TURN; q++) yes += call((first) + place(mix(q + round * TURN), range)); \
    sink += yes; (now() - t) / TURN; })

// the same, but each question waits for the answer to the last one
#define ALONE(call, first, range) ({ uint64_t last = 0, z = zero; double t = now(); \
    for (uint64_t q = 0; q < TURN; q++) last = call((first) + place(mix((q + round * TURN) | (last & z)), range)); \
    sink += last; (now() - t) / TURN; })

static Filter plain, block, small;
// always looks at all k places and has no jump that depends on a bit
static inline int ask_all(const Filter *f, uint64_t key) {
    uint64_t h = mix(key), step = mix(h) | 1, all = 1;
    for (int i = 0; i < f->k; i++, h += step) { uint64_t p = place(h, f->m); all &= f->w[p >> 6] >> (p & 63); }
    return all;
}
static inline int all_block(const Filter *f, uint64_t key) {
    uint64_t h = mix(key), g = mix(h), all = 1; const uint64_t *b = f->w + 8 * place(h, f->m / 512);
    for (int i = 0; i < f->k; i++, g >>= 9) all &= b[g >> 6 & 7] >> (g & 63);
    return all;
}
static int in_plain(uint64_t k) { return ask(&plain, k); }
static int in_plain_all(uint64_t k) { return ask_all(&plain, k); }
static int in_block_all(uint64_t k) { return all_block(&block, k); }
static int in_block(uint64_t k) { return ask_block(&block, k); }
static int in_small(uint64_t k) { return ask(&small, k); }
static int in_small_all(uint64_t k) { return ask_all(&small, k); }
// a hash of only 32 bits, stretched to 64
static uint64_t thin(uint64_t k) { return mix(k) >> 32; }
static int count(void);

int main(int argc, char **argv) {
    double t, build[2];
    plain = make(10 * KEYS, 7); block = make(10 * KEYS, 7); small = make(10 * 800000, 7);
    t = now(); for (uint64_t i = 0; i < KEYS; i++) add(&plain, i); build[0] = (now() - t) / KEYS;
    t = now(); for (uint64_t i = 0; i < KEYS; i++) add_block(&block, i); build[1] = (now() - t) / KEYS;
    for (uint64_t i = 0; i < 800000; i++) add(&small, i);
    if (argc > 1) return count();

    const char *name[] = {"plain, 125 MB, stops at a 0", "plain, 125 MB, all 7 looks", "blocks, 125 MB", "plain, 1 MB, stops at a 0", "plain, 1 MB, all 7 looks",
                          "alone: plain, all 7 looks", "alone: blocks, all 7 looks"};
    double best[7][2];
    for (uint64_t round = 0; round <= TURNS; round++) {     // round 0 warms up
        double r[7][2] = {
            {TIME(in_plain, STRANGER, STRANGER), TIME(in_plain, 0, KEYS)},
            {TIME(in_plain_all, STRANGER, STRANGER), TIME(in_plain_all, 0, KEYS)},
            {TIME(in_block, STRANGER, STRANGER), TIME(in_block, 0, KEYS)},
            {TIME(in_small, STRANGER, STRANGER), TIME(in_small, 0, 800000)},
            {TIME(in_small_all, STRANGER, STRANGER), TIME(in_small_all, 0, 800000)},
            {ALONE(in_plain_all, STRANGER, STRANGER), ALONE(in_plain_all, 0, KEYS)},
            {ALONE(in_block_all, STRANGER, STRANGER), ALONE(in_block_all, 0, KEYS)}};
        for (int f = 0; f < 7 && round; f++) for (int c = 0; c < 2; c++)
            if (round == 1 || r[f][c] < best[f][c]) best[f][c] = r[f][c];
    }
    puts("ns per question, best of 25   for a no   for a yes");
    for (int f = 0; f < 7; f++)
        printf("%-27s %10.1f %11.1f\n", name[f], best[f][0], best[f][1]);
    printf("adding a key: plain %.1f ns, blocks %.1f ns\n", build[0], build[1]);
    return 0;
}

// wrong answers, two customers, and a hash that's too short
static int count(void) {
    uint64_t a = 0, b = 0, lost = 0;
    for (uint64_t q = 0; q < 10 * ASKED; q++) { a += ask(&plain, STRANGER + q); b += ask_block(&block, STRANGER + q); 
        lost += (ask(&plain, STRANGER + q) != ask_all(&plain, STRANGER + q)) + (ask_block(&block, STRANGER + q) != all_block(&block, STRANGER + q)); }
    for (uint64_t i = 0; i < KEYS; i += 10) lost += !ask(&plain, i) + !ask_block(&block, i);
    printf("wrong yes in 10,000,000: plain %.3f %%, blocks %.3f %%, denied of 10,000,000 asked: %llu\n", a / 1e5, b / 1e5, lost);

    // two customers: the first who gets a no at the second place, and the first who gets a wrong yes
    uint64_t mila = 0, ignaz = 0;
    for (uint64_t q = STRANGER; !mila || !ignaz; q++) {
        int set = 0; uint64_t h = mix(q), step = mix(h) | 1;
        for (; set < 7; set++, h += step) { uint64_t p = place(h, plain.m); if (!(plain.w[p >> 6] >> (p & 63) & 1)) break; }
        if (set == 1 && !mila) mila = q;
        if (set == 7 && !ignaz) ignaz = q;
    }
    for (int c = 0; c < 2; c++) {
        uint64_t q = c ? ignaz : mila, h = mix(q), step = mix(h) | 1;
        printf("%s asks for record %llu:", c ? "Ignaz" : "Mila", q);
        for (int i = 0; i < 7; i++, h += step) {
            uint64_t p = place(h, plain.m); int bit = plain.w[p >> 6] >> (p & 63) & 1;
            printf(" %llu=%d", p, bit); if (!bit) break;
        }
        puts("");
    }

    for (uint64_t i = 0; i < plain.m / 64 + 8; i++) plain.w[i] = 0;
    for (uint64_t i = 0; i < KEYS; i++) add(&plain, thin(i));
    for (uint64_t q = a = 0; q < 10 * ASKED; q++) a += ask(&plain, thin(STRANGER + q));
    printf("the same plain filter with a hash of 32 bits: %.3f %%\n", a / 1e5);
    return lost != 0;
}
