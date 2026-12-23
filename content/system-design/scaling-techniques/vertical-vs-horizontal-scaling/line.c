// Threads that count: all in one number, each in its own number, each in its own cache line. Compiled and started by line.py.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <time.h>
#define ROUNDS 20000000L
static _Alignas(128) _Atomic long numbers[8 * 16];      // 8 bytes each, so 16 of them fill one line of 128 bytes
static int step;                                        // 0: all use the same number, 1: neighbors, 16: one line each
static void *count(void *who) {
    _Atomic long *mine = &numbers[(long)who * step];
    for (long i = 0; i < ROUNDS; i++) atomic_fetch_add_explicit(mine, 1, memory_order_relaxed);
    return 0;
}
int main(void) {
    int steps[] = {0, 1, 16};
    printf("threads  one number  own number, same line  own line   (million a second, all threads together)\n");
    for (int n = 1; n <= 8; n *= 2) {
        double rate[3];
        for (int k = 0; k < 3; k++) {
            pthread_t t[8]; struct timespec a, b;
            step = steps[k];
            clock_gettime(CLOCK_MONOTONIC, &a);
            for (long i = 0; i < n; i++) pthread_create(&t[i], 0, count, (void *)i);
            for (int i = 0; i < n; i++) pthread_join(t[i], 0);
            clock_gettime(CLOCK_MONOTONIC, &b);
            rate[k] = n * ROUNDS / 1e6 / ((b.tv_sec - a.tv_sec) + (b.tv_nsec - a.tv_nsec) / 1e9);
        }
        printf("%7d %11.0f %22.0f %9.0f\n", n, rate[0], rate[1], rate[2]);
    }
}
