// Time of one call through a table against the number of kinds. Words: kinds, or: repeat. Started by speed.py.
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <time.h>
enum { MANY = 65536, MOST = 16 };
typedef struct Pen Pen;
typedef struct { double (*area)(const Pen *); } Card;
struct Pen { const Card *card; double a; };
#define KIND(n) __attribute__((noinline)) static double area##n(const Pen *p) { return p->a * (n + 1); }
KIND(0) KIND(1) KIND(2) KIND(3) KIND(4) KIND(5) KIND(6) KIND(7) KIND(8) KIND(9) KIND(10) KIND(11) KIND(12) KIND(13) KIND(14) KIND(15)
static const Card cards[MOST] = { {area0},{area1},{area2},{area3},{area4},{area5},{area6},{area7},{area8},{area9},{area10},{area11},{area12},{area13},{area14},{area15} };
static uint32_t dice = 42;
static uint32_t roll(void) { dice ^= dice << 13; dice ^= dice >> 17; dice ^= dice << 5; return dice; }
static double now(void) { struct timespec t; clock_gettime(CLOCK_UPTIME_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
__attribute__((noinline)) static double total(const Pen *p) {
    double sum = 0;
    for (int i = 0; i < MANY; i++) sum += p[i].card->area(&p[i]);
    return sum;
}
static Pen rows[12][MANY];
static double best[12];
static void measure(int n, int rounds) {                            // the rows take turns, the fastest round counts
    volatile double sink;
    for (int r = 0; r < n; r++) best[r] = 1e30;
    for (int k = 0; k < rounds; k++) for (int r = 0; r < n; r++) {
        double start = now(); sink = total(rows[r]);
        double t = (now() - start) / MANY;
        if (t < best[r]) best[r] = t;
    }
    (void)sink;
}
int main(int argc, char **argv) {
    if (argc == 2 && !strcmp(argv[1], "kinds")) {
        const int kinds[6] = { 1, 2, 3, 4, 8, 16 };
        for (int k = 0; k < 6; k++) for (int i = 0; i < MANY; i++) {
            rows[2 * k][i] = (Pen){ &cards[i % kinds[k]], 1 };       // the same short round again and again
            rows[2 * k + 1][i] = (Pen){ &cards[roll() % kinds[k]], 1 };
        }
        measure(12, 400);
        printf("kinds   in turns   at random\n");
        for (int k = 0; k < 6; k++) printf("%5d %7.2f ns %8.2f ns\n", kinds[k], best[2 * k], best[2 * k + 1]);
    } else {
        const int after[9] = { 12, 100, 500, 1000, 2000, 4000, 8000, 16000, MANY };
        for (int k = 0; k < 9; k++) for (int i = 0; i < MANY; i++)
            rows[k][i] = (Pen){ i < after[k] ? &cards[roll() % 3] : rows[k][i - after[k]].card, 1 };
        measure(9, 500);
        printf("3 kinds at random, the same row again after\n");
        for (int k = 0; k < 9; k++) printf("%6d pens %7.2f ns\n", after[k], best[k]);
    }
}
