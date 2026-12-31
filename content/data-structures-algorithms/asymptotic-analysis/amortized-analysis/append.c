/* append.c, for macOS: the time of each single append of 8 bytes, 16,777,217 appends in a row.
   Build and run: python3 append.py */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <time.h>

enum { N = 16777217, FIRST = 2048, ROUNDS = 5, WAYS = 5 };
static const char *names[WAYS] = {"double and copy", "two buffers", "two buffers, old kept", "reserved", "reserved and touched"};
static double tick;

static inline uint64_t now(void) { return clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
static uint64_t *room(size_t n) {              /* always fresh pages from the system */
    void *p = mmap(0, n * 8, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANON, -1, 0);
    if (p == MAP_FAILED) { perror("mmap"); exit(1); }
    return p;
}

typedef struct { double total, growth, other, border, plain; } Result;
static double at_growth[16], between[16];       /* one line per capacity, smallest round */

static Result run(int way) {
    size_t capacity = way >= 3 ? N : FIRST, old_capacity = 0, moved = 0;
    uint64_t *a = room(capacity), *old = 0;
    if (way == 4) memset(a, 1, capacity * 8);
    double growth = 0, other = 0, border = 0, plain = 0, stretch = 0;
    size_t borders = 0, plains = 0;
    int line = 0;
    uint64_t start = now(), t = start;
    for (size_t n = 0; n < N; n++) {
        int grew = 0;
        if (n == capacity) {
            grew = 1;
            uint64_t *bigger = room(2 * capacity);
            if (way == 0) { memcpy(bigger, a, n * 8); munmap(a, capacity * 8); }
            else { old = a; old_capacity = capacity; moved = 0; }
            a = bigger; capacity *= 2;
        }
        a[n] = n;
        for (int k = 0; k < 2 && moved < old_capacity; k++) {
            a[moved] = old[moved]; moved++;
            if (moved == old_capacity && way == 1) munmap(old, old_capacity * 8);   /* give it back */
        }
        __asm__ volatile("" : : "r"(a) : "memory");
        uint64_t u = now();
        double ns = u - t;
        t = u;
        if (grew) {
            if (way == 0) {
                if (!between[line] || stretch < between[line]) between[line] = stretch;
                line++; stretch = 0;
                if (!at_growth[line] || ns < at_growth[line]) at_growth[line] = ns;
            }
            if (ns > growth) growth = ns;
        } else {
            if (ns > other) other = ns;
            if (ns > stretch) stretch = ns;
            if (n % 2048 == 0) { border += ns; borders++; } else { plain += ns; plains++; }
        }
    }
    if (way == 0 && (!between[line] || stretch < between[line])) between[line] = stretch;
    uint64_t sum = 0;
    for (size_t i = 0; i < N; i++) sum += (old && i >= moved && i < old_capacity) ? old[i] : a[i];
    if (sum != (uint64_t)N * (N - 1) / 2) { puts("wrong values"); exit(1); }
    if (moved < old_capacity) munmap(old, old_capacity * 8);
    munmap(a, capacity * 8);
    return (Result){(double)(t - start) / N, growth, other, border / borders, plain / plains};
}

static int up(const void *a, const void *b) { double x = *(double *)a, y = *(double *)b; return (x > y) - (x < y); }

static void split(void) {                      /* the parts of one move of 8,388,608 values */
    size_t half = N / 2, bytes = half * 8;
    double least[5] = {1e18, 1e18, 1e18, 1e18, 1e18};
    for (int r = 0; r < ROUNDS; r++) {
        uint64_t *a = room(half), *b = room(2 * half);
        memset(a, 1, bytes);
        uint64_t t0 = now(); memcpy(b, a, bytes);
        uint64_t t1 = now(); memcpy(b, a, bytes);
        uint64_t t2 = now(); munmap(a, bytes);
        uint64_t t3 = now(); munmap(b, 2 * bytes);
        volatile uint64_t *c = room(half);     /* the control: nothing is copied */
        uint64_t t4 = now(); for (size_t i = 0; i < half; i += 2048) c[i] = 1;
        uint64_t t5 = now(); munmap((void *)c, bytes);
        uint64_t t6 = now();
        double part[5] = {t1 - t0, t2 - t1, t3 - t2, t5 - t4, t6 - t5};
        for (int k = 0; k < 5; k++) if (part[k] < least[k]) least[k] = part[k];
    }
    printf("\none move of 8,388,608 values (64 MiB), in us\n  copy into fresh pages %.0f, the same copy again %.0f, give the old ones back %.0f\n",
           least[0] / 1e3, least[1] / 1e3, least[2] / 1e3);
    printf("without any copying\n  touch each of 4,096 fresh pages once %.0f, give them back %.0f\n", least[3] / 1e3, least[4] / 1e3);
}

int main(void) {
    double v[WAYS][5][ROUNDS];
    for (int r = 0; r < ROUNDS; r++)
        for (int w = 0; w < WAYS; w++) {
            Result x = run(w);
            double f[5] = {x.total, x.growth, x.other, x.border, x.plain};
            for (int k = 0; k < 5; k++) v[w][k][r] = f[k];
        }
    printf("16,777,217 appends, %d rounds in turns. Times in ns, the clock's own time included\n", ROUNDS);
    printf("%-24s%12s%26s%26s%14s\n", "", "per append", "longest that grows", "longest other", "first on page");
    for (int w = 0; w < WAYS; w++) {
        for (int k = 0; k < 5; k++) qsort(v[w][k], ROUNDS, 8, up);
        printf("%-24s%12.1f%12.0f to %10.0f%12.0f to %10.0f%14.0f\n", names[w], v[w][0][0], v[w][1][0],
               v[w][1][ROUNDS - 1], v[w][2][0], v[w][2][ROUNDS - 1], v[w][3][0]);
    }
    puts("\ndouble and copy, smallest of the rounds\n    append    this one, ns    longest until the next growth, ns");
    for (int k = 1; k <= 14; k++) {
        printf("%10d%16.0f", (FIRST << (k - 1)) + 1, at_growth[k]);
        if (k < 14) printf("%22.0f\n", between[k]); else printf("%22s\n", "the row ends here");
    }
    split();
    return 0;
}
