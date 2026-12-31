// The same keys in four structures: how long does a search take, and how long to take one key out and put a new one in? cc -O2 bench.c -o bench && ./bench
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
struct node { int64_t key, value; struct node *left, *right; int64_t count; };
static struct node *root; static int64_t *sorted, *table, *wide; static int n, wides; static uint64_t mask;
#define READ(place) (*(volatile int64_t *)&(place))                      // really from memory: the compiler knows that it's x
static double now(void) { struct timespec t; clock_gettime(CLOCK_UPTIME_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static uint64_t s = 20; static uint64_t dice(void) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s * 0x2545F4914F6CDD1DULL; }
// every search answers with the smallest key >= x; here x is always there, so it's x itself
static int64_t in_tree(int64_t x) { struct node *p = root; while (p->key != x) p = x < p->key ? p->left : p->right; return READ(p->key); }
static int64_t in_array(int64_t x) { int lo = 0, hi = n; while (lo < hi) { int m = lo + (hi - lo) / 2; if (sorted[m] < x) lo = m + 1; else hi = m; } return sorted[lo]; }
static uint64_t slot(int64_t x) { uint64_t h = (uint64_t)x * 0x9E3779B97F4A7C15ULL; return (h ^ h >> 32) & mask; }
static int64_t in_table(int64_t x) { uint64_t i = slot(x); while (table[i] != x) i = (i + 1) & mask; return READ(table[i]); }
static int64_t in_wide(int64_t x) {                                    // 16 keys side by side in 128 bytes, 17 ways down
    int64_t best = INT64_MAX;
    for (int k = 0; k < wides;) { const int64_t *b = wide + 16L * k; int i = 0; for (int j = 0; j < 16; j++) i += b[j] < x; if (i < 16) best = b[i]; k = k * 17 + i + 1; }
    return best;
}
static int filled; static void fill(int k) { if (k >= wides) return; for (int i = 0; i < 16; i++) { fill(k * 17 + i + 1); wide[16L * k + i] = filled < n ? sorted[filled++] : INT64_MAX; } fill(k * 17 + 17); }
static void plant(struct node *new) { struct node **at = &root; while (*at) at = new->key < (*at)->key ? &(*at)->left : &(*at)->right; new->left = new->right = NULL; *at = new; }
static struct node *dig_out(int64_t key) {
    struct node **at = &root; while ((*at)->key != key) at = key < (*at)->key ? &(*at)->left : &(*at)->right;
    struct node *node = *at, *heir;
    if (!node->left) heir = node->right; else if (!node->right) heir = node->left;
    else { struct node **from = &node->right; while ((*from)->left) from = &(*from)->left; heir = *from; *from = heir->right; heir->right = node->right; heir->left = node->left; }
    *at = heir; return node;
}
static double signs(struct node *p, int depth) { return p ? depth + signs(p->left, depth + 1) + signs(p->right, depth + 1) : 0; }
static int place(int64_t x) { int lo = 0, hi = n; while (lo < hi) { int m = lo + (hi - lo) / 2; if (sorted[m] < x) lo = m + 1; else hi = m; } return lo; }
static void in_place(int64_t out, int64_t in) {                         // the array: one key out, one in
    int from = place(out); memmove(sorted + from, sorted + from + 1, 8L * (n - 1 - from)); n--;
    int to = place(in); memmove(sorted + to + 1, sorted + to, 8L * (n - to)); sorted[to] = in; n++;
}
int main(void) {
    enum { MOST = 1000000, BATCH = 4000 }; volatile int64_t nothing = 0; int64_t zero = nothing;
    double c = 1e18; for (int r = 0; r < 200; r++) { uint64_t x = 1; double t = now(); for (int i = 0; i < 10000; i++) __asm__("add %0, %0, #1" : "+r"(x)); t = now() - t; if (t < c) c = t; }
    printf("one addition after another: %.2f ns = 1 cycle\n", c / 10000);
    int64_t *key = malloc(8L * MOST), *ask = malloc(8L * BATCH);
    printf("     keys   tree   array   table    wide  ns per search | signs in the tree, ns each | tree   array  ns to exchange a key\n");
    for (n = 100; n <= MOST; n *= 10) {
        for (int i = 0; i < n; i++) key[i] = 2 * (int64_t)i;                                  // even keys, shuffled
        for (int i = n - 1; i > 0; i--) { int j = (int)(dice() % (uint64_t)(i + 1)); int64_t t = key[i]; key[i] = key[j]; key[j] = t; }
        struct node *pool = malloc(sizeof *pool * (size_t)n); sorted = malloc(8L * (n + 1L)); root = NULL;
        for (int i = 0; i < n; i++) { pool[i] = (struct node){.key = key[i], .value = i, .count = 1}; plant(&pool[i]); sorted[i] = 2 * (int64_t)i; }
        for (mask = 1; mask < 2u * n; mask *= 2) {} table = malloc(8L * mask); memset(table, 0xff, 8L * mask); mask--;
        for (int i = 0; i < n; i++) { uint64_t h = slot(key[i]); while (table[h] != -1) h = (h + 1) & mask; table[h] = key[i]; }
        wides = (n + 15) / 16; if (posix_memalign((void **)&wide, 128, 128L * wides)) return 1; filled = 0; fill(0);
        double mean = signs(root, 1) / n;
        int64_t (*search[4])(int64_t) = {in_tree, in_array, in_table, in_wide}; double best[4] = {1e18, 1e18, 1e18, 1e18}, change[2] = {1e18, 1e18};
        for (int r = 0; r < 60; r++) {
            for (int i = 0; i < BATCH; i++) ask[i] = key[dice() % (uint64_t)n];               // new questions in every round
            for (int w = 0; w < 4; w++) {
                int64_t last = 0; long wrong = 0; int64_t (*f)(int64_t) = search[(w + r) % 4]; double t = now();
                for (int i = 0; i < BATCH; i++) { last = f(ask[i] + (last & zero)); wrong += last != ask[i]; }   // each search waits for the answer before it
                t = (now() - t) / BATCH; if (wrong) { puts("wrong answer"); return 1; } if (t < best[(w + r) % 4]) best[(w + r) % 4] = t;
            }
        }
        for (int r = 0; r < 20; r++) {
            int times = n < 1000 ? n / 4 : 200; int64_t old[200], new[200];                       // 200 keys out, 200 others in, everything undone outside of the timer
            for (int i = 0; i < times; i++) { old[i] = 2 * ((int64_t)i * (n / times) + (int64_t)(dice() % (uint64_t)(n / times))); new[i] = 2 * (int64_t)(dice() % (uint64_t)n) + 1; }
            for (int i = times - 1; i > 0; i--) { int j = (int)(dice() % (uint64_t)(i + 1)); int64_t t = old[i]; old[i] = old[j]; old[j] = t; }
            for (int way = 0; way < 2; way++) {
                for (int i = 0; i < BATCH; i++) ask[i] = in_tree(key[dice() % (uint64_t)n]) + in_array(key[dice() % (uint64_t)n]);      // other searches in between
                double t = now(); for (int i = 0; i < times; i++) { if (way) in_place(old[i], new[i]); else { struct node *p = dig_out(old[i]); p->key = new[i]; plant(p); } }
                t = (now() - t) / times; if (t < change[way]) change[way] = t;
                for (int i = times - 1; i >= 0; i--) { if (way) in_place(new[i], old[i]); else { struct node *p = dig_out(new[i]); p->key = old[i]; plant(p); } }
            }
        }
        for (int i = 0; i < n; i++) if (sorted[i] != 2 * (int64_t)i || in_tree(sorted[i]) != sorted[i]) { puts("a key got lost"); return 1; }
        printf("%9d %6.1f %7.1f %7.1f %7.1f %15s| %9.1f %15.1f | %4.0f %7.0f\n", n, best[0], best[1], best[2], best[3], "", mean, best[0] / mean, change[0], change[1]);
        free(pool); free(sorted); free(table); free(wide);
    }
}
