// Account 7 holds 100, two threads withdraw 80 each, many thousand rounds.
// cc -O2 -o withdraw withdraw.c && ./withdraw versions | windows | logs      (withdraw.py does both)
#include <math.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
enum { PLAIN, PARTS, ONE_STEP };                  // three ways to withdraw
enum { SILENT, LOG_BEFORE, LOG_BETWEEN, NOTE_BEFORE, NOTE_BETWEEN };
static long plain;                                // the balance for PLAIN
static _Atomic long shared;                       // the balance for the other two
static atomic_int here[2];                        // both threads meet before and after each round
static int version, logging, rounds, window, spread, paid[2];
static double turns_per_ns;
static FILE *logfile;
static long notes[2][1024];                       // one buffer per thread, nobody waits for it

static void work(long turns) { for (long i = 0; i < turns; i++) __asm__ volatile(""); }
static void line(int me, int when, int round) {
    if (logging == when) fprintf(logfile, "round %d thread %d balance %ld\n", round, me, atomic_load(&shared));
    if (logging == when + 2) notes[me][round & 1023] = atomic_load(&shared);
}
static int withdraw(int me, int round, long turns) {
    line(me, LOG_BEFORE, round);
    if (version == PLAIN) {                       // plain accesses: data race and race condition
        long b = plain;
        if (b < 80) return 0;
        work(turns);
        plain = b - 80;
        return 1;
    }
    if (version == PARTS) {                       // every access is atomic, the pair is not
        if (atomic_load(&shared) < 80) return 0;
        line(me, LOG_BETWEEN, round);
        work(turns);
        atomic_fetch_sub(&shared, 80);
        return 1;
    }
    long b = atomic_load(&shared);                // the swap succeeds only if the balance is still b
    while (b >= 80) {
        work(turns);
        if (atomic_compare_exchange_strong(&shared, &b, b - 80)) return 1;
    }
    return 0;
}
static void meet(int me, int step) {
    atomic_store(&here[me], step);
    while (atomic_load(&here[1 - me]) < step) ;
}
static void one_side(int me, int r, unsigned *seed) {
    long wait = spread ? (long)(rand_r(seed) % (spread * 16) / 16.0 * turns_per_ns) : 0;   // start at any moment of the spread
    meet(me, 2 * r - 1);
    work(wait);
    paid[me] = withdraw(me, r, (long)(window * turns_per_ns));
    meet(me, 2 * r);
}
static void *second(void *arg) {
    unsigned seed = 77;
    for (int r = 1; r <= rounds; r++) one_side(1, r, &seed);
    return arg;
}
static long now(void) { return (long)clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
static double run(int v, int l, int w, int s, int n, long *lowest) {      // the share of rounds in which both are paid
    static unsigned seed = 1;
    version = v; logging = l; window = w; spread = s; rounds = n;
    turns_per_ns = 0;
    for (int i = 0; i < 5; i++) {                 // how many turns are one ns, with the clock of this moment
        long t = now(); work(100000); double x = 100000.0 / (now() - t);
        if (x > turns_per_ns) turns_per_ns = x;
    }
    atomic_store(&here[0], 0); atomic_store(&here[1], 0);
    plain = 100; atomic_store(&shared, 100);
    long twice = 0; *lowest = 100;
    pthread_t t;
    pthread_create(&t, NULL, second, NULL);
    for (int r = 1; r <= n; r++) {
        one_side(0, r, &seed);
        long end = v == PLAIN ? plain : atomic_load(&shared);
        if (paid[0] + paid[1] == 2) twice++;
        if (end < *lowest) *lowest = end;
        plain = 100; atomic_store(&shared, 100);
    }
    pthread_join(t, NULL);
    return 100.0 * twice / n;
}
static int by_size(const void *a, const void *b) { double x = *(double *)a, y = *(double *)b; return (x > y) - (x < y); }
static double five(const char *name, int v, int l, int w, int s, int n, int show) {     // five runs: the median (lowest to highest)
    double p[5]; long lowest = 100, x;
    for (int i = 0; i < 5; i++) { p[i] = run(v, l, w, s, n, &x); if (x < lowest) lowest = x; }
    qsort(p, 5, sizeof *p, by_size);
    char range[40]; snprintf(range, sizeof range, "(%.2f to %.2f)", p[0], p[4]);
    printf("%-*s%6.2f %% %-18s", show < 0 ? 2 : 32, name, p[2], range);
    if (show > 0) printf("  lowest balance %4ld", lowest);
    return p[2];
}
int main(int argc, char **argv) {
    const char *what = argc > 1 ? argv[1] : "";
    logfile = tmpfile();
    if (!strcmp(what, "versions")) {
        printf("both paid, median (lowest to highest) of five runs of 100,000 rounds, window 50 ns, start at any moment of 1,000 ns\n");
        five("plain", PLAIN, SILENT, 50, 1000, 100000, 1); puts("");
        five("atomic parts", PARTS, SILENT, 50, 1000, 100000, 1); puts("");
        five("one step", ONE_STEP, SILENT, 50, 1000, 100000, 1); puts("");
    } else if (!strcmp(what, "windows")) {
        int w[] = {0, 10, 20, 50, 100, 200, 300, 500, 700, 1000};
        printf("window     both start together          start at any moment of 1,000 ns  formula   as if wider by\n");
        for (int i = 0; i < 10; i++) {
            char name[40]; double q = 1 - w[i] / 1000.0;
            snprintf(name, sizeof name, "%4d ns", w[i]);
            printf("%s", name); five("", PARTS, SILENT, w[i], 0, 20000, -1); double p = five("", PARTS, SILENT, w[i], 1000, 20000, -1);
            printf("     %6.2f %%", 100 * (1 - q * q));
            if (w[i] < 1000) printf("   %9.0f ns", 1000 * (1 - sqrt(1 - p / 100)) - w[i]);      // the formula, solved for the window
            puts("");
        }
    } else if (!strcmp(what, "logs")) {
        printf("both paid, median (lowest to highest) of five runs of 50,000 rounds, window 50 ns, start at any moment of 1,000 ns\n");
        five("no log line", PARTS, SILENT, 50, 1000, 50000, 0); puts("");
        five("log line before the check", PARTS, LOG_BEFORE, 50, 1000, 50000, 0); puts("");
        five("log line between check and act", PARTS, LOG_BETWEEN, 50, 1000, 50000, 0); puts("");
        five("own buffer, before the check", PARTS, NOTE_BEFORE, 50, 1000, 50000, 0); puts("");
        five("own buffer, between", PARTS, NOTE_BETWEEN, 50, 1000, 50000, 0); puts("");
    } else { puts("say versions, windows or logs"); return 1; }
    return 0;
}
