// Four ways to take a token in memory. Built and started by bench.py.
#include <pthread.h>
#include <pthread/qos.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#define KEYS 12000
#define PRICE 1                                   // ns per token: refills so fast that every request passes
#define SIZE 1000000000LL                         // most time that a bucket can save, in ns
typedef struct { pthread_mutex_t lock; int64_t saved, last; } bucket;            // saved time instead of tokens
static bucket jar[KEYS];
static _Atomic int64_t empty_at;                  // the same bucket as ONE number: when it was last empty
static int64_t few;                               // for the run without a lock: tokens and no refill
static int urgent;                                // 1: ask macOS for the fast cores
static int mode; static long loops; static atomic_int ready;
static int64_t now(void) { return clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
static int take(bucket *b) {
    int64_t t = now(), s = b->saved + (t - b->last);
    if (s > SIZE) s = SIZE;
    b->last = t;
    int ok = s >= PRICE;
    b->saved = ok ? s - PRICE : s;
    return ok;
}
static int take_cas(void) {
    int64_t old = atomic_load(&empty_at), t, base;
    do { t = now(); base = t - old > SIZE ? t - SIZE : old; if (t - base < PRICE) return 0; }
    while (!atomic_compare_exchange_weak(&empty_at, &old, base + PRICE));        // somebody was faster: again
    return 1;
}
static void *work(void *arg) {
    if (urgent) pthread_set_qos_class_self_np(QOS_CLASS_USER_INTERACTIVE, 0);
    uint32_t r = 7919 * (uint32_t)((long)arg + 1); long passed = 0;
    ready++; while (ready < 0) {}
    for (long i = 0; i < loops; i++) {
        if (mode == 0) { int64_t f = *(volatile int64_t *)&few; if (f > 0) { *(volatile int64_t *)&few = f - 1; passed++; } }
        else if (mode == 1) { pthread_mutex_lock(&jar[0].lock); passed += take(&jar[0]); pthread_mutex_unlock(&jar[0].lock); }
        else if (mode == 2) passed += take_cas();
        else { r = r * 1664525u + 1013904223u; bucket *b = &jar[(r >> 8) % KEYS];
               pthread_mutex_lock(&b->lock); passed += take(b); pthread_mutex_unlock(&b->lock); }
    }
    return (void *)passed;
}
static double run(int m, int threads, long n, long *passed) {
    pthread_t id[16]; mode = m; loops = n; *passed = 0; ready = -threads; few = n;
    int64_t start = now();
    for (long i = 0; i < threads; i++) pthread_create(&id[i], 0, work, (void *)i);
    for (int i = 0; i < threads; i++) { void *p; pthread_join(id[i], &p); *passed += (long)p; }
    return (double)(now() - start) / ((double)n * threads);
}
static int by_size(const void *a, const void *b) { double x = *(const double *)a, y = *(const double *)b; return (x > y) - (x < y); }
static void spread(void) {
    long p; double ns[11];
    printf("ns per request, 8 threads, one bucket, 11 rounds\n%-36s%9s%9s%9s\n", "", "quickest", "middle", "slowest");
    for (urgent = 0; urgent < 2; urgent++) for (int m = 1; m <= 2; m++) {
        for (int i = 0; i < 11; i++) ns[i] = run(m, 8, 400000, &p);
        qsort(ns, 11, sizeof *ns, by_size);
        printf("%-18s%-18s%9.0f%9.0f%9.0f\n", m == 1 ? "lock" : "compare-and-swap", urgent ? "marked as urgent" : "as they come", ns[0], ns[5], ns[10]);
    }
}
int main(int argc, char **argv) {
    const char *name[] = {"", "one bucket, one lock", "one bucket, compare-and-swap", "12,000 buckets, a lock each"};
    for (int i = 0; i < KEYS; i++) pthread_mutex_init(&jar[i].lock, 0);
    if (argc > 1) { spread(); return 0; }
    long p;
    printf("%-32s%14s%22s\n", "", "1 thread", "8 threads");
    for (int m = 1; m <= 3; m++) {
        double best[2] = {1e9, 1e9};
        for (int round = 0; round < 5; round++) for (int k = 0; k < 2; k++) {
            double ns = run(m, k ? 8 : 1, k ? 400000 : 2000000, &p); if (ns < best[k]) best[k] = ns; }
        printf("%-32s%8.0f ns/op%8.0f ns/op = %3.0f M/s\n", name[m], best[0], best[1], 1000 / best[1]);
    }
    long most = 0, least = 1L << 60, n = 1000000;
    for (int round = 0; round < 5; round++) { run(0, 8, n, &p); if (p > most) most = p; if (p < least) least = p; }
    printf("no lock, 1,000,000 tokens, 8 threads ask 1,000,000 times each: %.1f to %.1f million pass\n", least / 1e6, most / 1e6);
}
