// Counts wrong answers. Run it with: python3 measure.py bits | hashes | fill | few | blocked
#include <string.h>
#include "filter.h"
#define N 1000000ull
#define ASKED 10000000ull

static double formula(double m, double n, int k) { return pow(1 - exp(-k * n / m), k); }

static double wrong(const Filter *f, double *looks) {       // strangers have other numbers than the keys
    uint64_t yes = 0, seen = 0;
    for (uint64_t q = 0; q < ASKED; q++) {
        uint64_t h = mix(1ull << 40 | q), step = mix(h) | 1; int i = 0;
        for (; i < f->k; i++, h += step) { uint64_t p = place(h, f->m); seen++; if (!(f->w[p >> 6] >> (p & 63) & 1)) break; }
        yes += i == f->k;
    }
    *looks = (double)seen / ASKED;
    return (double)yes / ASKED;
}
static uint64_t denied(const Filter *f, uint64_t n) { uint64_t d = 0; for (uint64_t i = 0; i < n; i++) d += !ask(f, i); return d; }

static void row(const char *name, uint64_t m, uint64_t n, int k, uint64_t *lost) {
    Filter f = make(m, k); double looks;
    for (uint64_t i = 0; i < n; i++) add(&f, i);
    double w = wrong(&f, &looks); *lost += denied(&f, n);
    printf("%s %6d %12.4f %% %12.4f %% %10.2f\n", name, k, 100 * w, 100 * formula(m, n, k), looks);
    free(f.w);
}

int main(int argc, char **argv) {
    const char *what = argc > 1 ? argv[1] : ""; uint64_t lost = 0; char name[40];
    if (!strcmp(what, "bits")) {
        puts("bits per key hashes  wrong, counted   by formula  looks per question");
        for (int b = 2; b <= 20; b += 2) { int k = (int)(b * 0.6931 + 0.5); snprintf(name, 40, "%12d", b); row(name, b * N, N, k, &lost); }
    } else if (!strcmp(what, "hashes")) {
        puts("10 bits, with hashes  wrong, counted  by formula  looks per question");
        for (int k = 1; k <= 16; k++) row("            ", 10 * N, N, k, &lost);
    } else if (!strcmp(what, "fill")) {
        puts("keys / plan  hashes  wrong, counted   by formula  looks per question");
        for (int t = 2; t <= 20; t += t < 8 ? 1 : 4) { snprintf(name, 40, "%11.2f", t / 4.0); row(name, 10 * N, t * N / 4, 7, &lost); }
    } else if (!strcmp(what, "few")) {                      // many small filters: seven hashes against two
        puts("keys  bits  filters   7 independent   2 hashes   by formula");
        for (int n = 10; n <= 10000; n *= 10) {
            uint64_t m = 10 * n, rounds = 10000000 / n / 4, w7 = 0, w2 = 0, asked = 0;
            for (uint64_t r = 0; r < rounds; r++) {
                Filter a = make(m, 7), b = make(m, 7);
                for (int i = 0; i < n; i++) {
                    uint64_t key = r << 32 | i; add(&b, key);
                    for (int j = 0; j < 7; j++) { uint64_t p = place(mix(key * 8 + j + (1ull << 63)), m); a.w[p >> 6] |= 1ull << (p & 63); }
                }
                for (int q = 0; q < 4 * n; q++, asked++) {
                    uint64_t key = r << 32 | 1u << 31 | q; int j = 0; w2 += ask(&b, key);
                    for (; j < 7; j++) { uint64_t p = place(mix(key * 8 + j + (1ull << 63)), m); if (!(a.w[p >> 6] >> (p & 63) & 1)) break; }
                    w7 += j == 7;
                }
                free(a.w); free(b.w);
            }
            printf("%5d %6llu %7llu %12.3f %% %9.3f %% %9.3f %%\n", n, m, rounds, 100.0 * w7 / asked, 100.0 * w2 / asked, 100 * formula(m, n, 7));
        }
    } else if (!strcmp(what, "blocked")) {
        puts("bits per key  hashes        plain  blocks of 512");
        for (int b = 6; b <= 16; b += 2) {
            int k = (int)(b * 0.6931 + 0.5); if (k > 7) k = 7;
            Filter p = make(b * N, k), c = make(b * N, k); uint64_t wp = 0, wc = 0;
            for (uint64_t i = 0; i < N; i++) { add(&p, i); add_block(&c, i); }
            for (uint64_t i = 0; i < N; i++) lost += !ask(&p, i) + !ask_block(&c, i);
            for (uint64_t q = 0; q < ASKED; q++) { wp += ask(&p, 1ull << 40 | q); wc += ask_block(&c, 1ull << 40 | q); }
            printf("%12d %7d %10.4f %% %10.4f %%\n", b, k, 100.0 * wp / ASKED, 100.0 * wc / ASKED);
            free(p.w); free(c.w);
        }
    } else return puts("usage: python3 measure.py bits | hashes | fill | few | blocked"), 2;
    if (strcmp(what, "few")) printf("keys that were added and denied: %llu\n", lost);
    return lost != 0;
}
