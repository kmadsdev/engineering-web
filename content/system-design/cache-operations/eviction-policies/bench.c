// What a hit costs: LRU's lock and six pointers against one bit. Build: cc -O2 -o bench bench.c -lm -lpthread
// Reads only, and every key is in the cache. Finding the key isn't measured, only what the policy adds.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <pthread.h>
#include <stdatomic.h>
#include <time.h>
#define N 100000
#define R 4000000
#define E N                                     // the ring's end
struct node { struct node *prev, *next; };
static struct node n[N + 1];
static _Atomic unsigned char dot[N];
static _Atomic unsigned bumped[N];
static int trace[1 << 20];
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static _Atomic int go; static int mode, threads;
static void bump(struct node *x) {
    x->prev->next = x->next; x->next->prev = x->prev;
    x->prev = &n[E]; x->next = n[E].next; x->next->prev = x; n[E].next = x;
}
static void *work(void *arg) {
    int at = (int)(long)arg * 130003;
    while (!go) ;
    for (int i = 0; i < R / threads; i++) {
        int k = trace[(at + i) & ((1 << 20) - 1)];
        if (mode == 0 || (mode == 1 && !bumped[k])) {       // LRU, or LRU that moves an entry once in a while
            pthread_mutex_lock(&lock); bump(&n[k]); pthread_mutex_unlock(&lock);
            if (mode) atomic_store_explicit(&bumped[k], 1, memory_order_relaxed);
        }
        if (mode == 2 && !atomic_load_explicit(&dot[k], memory_order_relaxed))
            atomic_store_explicit(&dot[k], 1, memory_order_relaxed);
    }
    return 0;
}
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec * 1e-9; }
static double run(int m, int th) {
    double best = 1e9;
    for (int rep = 0; rep < 5; rep++) {
        pthread_t t[8]; mode = m; threads = th; go = 0;
        for (int i = 0; i <= N; i++) { n[i].next = &n[i == N ? 0 : i + 1]; n[i].prev = &n[i ? i - 1 : N]; }
        for (int i = 0; i < N; i++) dot[i] = 0, bumped[i] = 0;
        for (long i = 0; i < th; i++) pthread_create(&t[i], 0, work, (void *)i);
        double a = now(); go = 1;
        for (int i = 0; i < th; i++) pthread_join(t[i], 0);
        double d = now() - a; if (d < best) best = d;
    }
    return best;
}
int main(void) {
    static double cdf[N]; double sum = 0;
    for (int i = 0; i < N; i++) cdf[i] = sum += pow(i + 1, -0.8);
    srand(7);
    for (int i = 0; i < 1 << 20; i++) {
        double u = (rand() + 0.5) / 2147483648.0 * sum; int lo = 0, hi = N - 1;
        while (lo < hi) { int m = (lo + hi) / 2; if (cdf[m] < u) lo = m + 1; else hi = m; }
        trace[i] = lo;
    }
    printf("threads   LRU, ns a hit   M hits/s   LRU, first hit only, M hits/s   one bit, M hits/s\n");
    for (int th = 1; th <= 8; th *= 2) {
        double l = run(0, th), b = run(1, th), c = run(2, th);
        printf("%7d%16.0f%11.0f%32.0f%20.0f\n", th, l * 1e9 * th / R, R / l / 1e6, R / b / 1e6, R / c / 1e6);
    }
}
