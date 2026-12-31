// How many wake-ups get lost when the push doesn't take the lock? The gap between the look and the sleep grows from row to row.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
enum { ROUNDS = 5000, GAPS = 8, STEPS_PER_100_NS = 244 };        // one step takes one cycle, this computer runs at 2.44 GHz
static const int gaps[GAPS] = {0, 50, 100, 200, 400, 800, 1200, 1600};
static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t not_empty = PTHREAD_COND_INITIALIZER;
static atomic_int count;
static atomic_long taken;
static int gap;
static double now(void) {
    struct timespec t;
    clock_gettime(CLOCK_MONOTONIC_RAW, &t);
    return t.tv_sec * 1e9 + t.tv_nsec;
}
static void work(int ns) { for (long i = (long)ns * STEPS_PER_100_NS / 100; i > 0; i--) __asm__ volatile("" : "+r"(i)); }
static void *consumer(void *arg) {                               // correct on its side: lock, loop, wait
    for (long r = 0; r < ROUNDS; r++) {
        pthread_mutex_lock(&m);
        while (count == 0) { work(gap); pthread_cond_wait(&not_empty, &m); }
        count--;
        pthread_mutex_unlock(&m);
        taken++;
    }
    return arg;
}
static long lost_wakeups(int locked) {
    long lost = 0;
    pthread_t t;
    count = 0; taken = 0;
    pthread_create(&t, NULL, consumer, NULL);
    for (long r = 0; r < ROUNDS; r++) {
        while (taken < r) { }
        work(rand() % 2000);                                     // the push comes 0 to 2 microseconds after the last item
        if (locked) pthread_mutex_lock(&m);
        count++;
        if (locked) pthread_mutex_unlock(&m);
        pthread_cond_signal(&not_empty);
        for (double limit = now() + 1e6; taken <= r;)            // a millisecond without an answer: lost. Call once more
            if (now() > limit) { lost++; pthread_cond_signal(&not_empty); limit = now() + 1e6; }
    }
    pthread_join(t, NULL);
    return lost;
}
int main(void) {
    work(200000000);                                             // 0.2 s to get the clock up
    double start = now();
    work(10000000);
    printf("10 ms of work took %.1f ms\n", (now() - start) / 1e6);
    printf("   gap    push without the lock    push under the lock\n");
    for (int g = 0; g < GAPS; g++) {
        gap = gaps[g];
        long without = lost_wakeups(0), under = lost_wakeups(1);
        printf("%4d ns   %4ld of %d = %4.1f %%   %4ld of %d\n", gap, without, ROUNDS, 100.0 * without / ROUNDS, under, ROUNDS);
    }
}
