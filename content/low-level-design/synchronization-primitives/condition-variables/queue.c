// 1, 3 and 10 places, 11 producers and 11 consumers, three ways to wake, seven runs of 0.15 s each.
// Run: python3 hang.py, or cc -O2 -o queue queue.c && ./queue
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <time.h>
enum { THREADS = 11, RUNS = 7 };
static pthread_mutex_t m;
static pthread_cond_t not_empty, not_full;
static atomic_int count, stop, asleep_p, asleep_c;
static atomic_long taken, futile;
static int slots, way;                                     // way 0: one condition, signal. 1: one, broadcast. 2: two, signal
static void wait_for(pthread_cond_t *c, atomic_int *asleep) { (*asleep)++; pthread_cond_wait(c, &m); (*asleep)--; }
static void tell(pthread_cond_t *c) { if (way == 1) pthread_cond_broadcast(c); else pthread_cond_signal(c); }
static void *worker(void *arg) {
    int producer = arg != NULL;
    pthread_cond_t *mine = producer && way == 2 ? &not_full : &not_empty;
    pthread_cond_t *other = !producer && way == 2 ? &not_full : &not_empty;
    while (!stop) {
        pthread_mutex_lock(&m);
        for (int woken = 0; !stop && count == (producer ? slots : 0); woken = 1) {
            if (woken) futile++;
            wait_for(mine, producer ? &asleep_p : &asleep_c);
        }
        if (!stop) { count += producer ? 1 : -1; taken += !producer; tell(other); }
        pthread_mutex_unlock(&m);
    }
    return NULL;
}
static int one_run(double ms) {                            // 1: everybody is asleep
    pthread_t t[2 * THREADS];
    count = 0; asleep_p = asleep_c = 0; stop = 0;
    for (int i = 0; i < 2 * THREADS; i++) pthread_create(&t[i], NULL, worker, i % 2 ? &m : NULL);
    int hangs = 0;
    long last = -1;
    for (double passed = 0; passed < ms && !hangs; passed += 10) {      // two looks, 10 ms apart: all asleep, nothing moved
        nanosleep(&(struct timespec){0, 10000000}, NULL);
        hangs = asleep_p + asleep_c == 2 * THREADS && taken == last;
        last = taken;
    }
    stop = 1;
    pthread_mutex_lock(&m);
    pthread_cond_broadcast(&not_empty); pthread_cond_broadcast(&not_full);
    pthread_mutex_unlock(&m);
    for (int i = 0; i < 2 * THREADS; i++) pthread_join(t[i], NULL);
    return hangs;
}
int main(void) {
    const char *name[] = {"one condition, signal", "one condition, broadcast", "two conditions, signal"};
    pthread_mutex_init(&m, NULL); pthread_cond_init(&not_empty, NULL); pthread_cond_init(&not_full, NULL);
    printf("places  way to wake                hangs         items   woken for nothing, per item\n");
    for (way = 0; way < 3; way++)
        for (slots = 1; slots <= 10; slots = slots == 1 ? 3 : slots == 3 ? 10 : 11) {
            int hung = 0;
            taken = 0; futile = 0;
            for (int r = 0; r < RUNS; r++) hung += one_run(150);
            printf("%6d  %-24s %2d of %d %13ld   %.2f\n", slots, name[way], hung, RUNS, (long)taken, (double)futile / taken);
        }
}
