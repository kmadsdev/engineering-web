// Signal before or after the unlock: when does the sleeper have the item, and how often did it have to stop?
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
enum { WAYS = 4, ITEMS = 1000, ROUNDS = 7, STEPS_PER_100_NS = 244 };
static const char *name[WAYS] = {"unlock, then signal", "signal, then unlock", "signal, 20 us of work, unlock", "20 us of work, signal, unlock"};
static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t c = PTHREAD_COND_INITIALIZER;
static int count;
static atomic_int asleep, taken;
static double got, took[WAYS][ITEMS];
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC_RAW, &t); return t.tv_sec * 1e6 + t.tv_nsec / 1e3; }
static void work(int ns) { for (long i = (long)ns * STEPS_PER_100_NS / 100; i > 0; i--) __asm__ volatile("" : "+r"(i)); }
static void *consumer(void *arg) {
    pthread_mutex_lock(&m);
    for (int i = 0; i < ITEMS; i++) {
        while (!count) { asleep = 1; pthread_cond_wait(&c, &m); }
        got = now(); count = 0; asleep = 0; taken = i + 1;
    }
    pthread_mutex_unlock(&m);
    return arg;
}
static int smaller(const void *a, const void *b) { return *(double *)a < *(double *)b ? -1 : 1; }
int main(void) {
    double least[WAYS] = {0};
    for (int r = 0; r < ROUNDS; r++)
        for (int way = 0; way < WAYS; way++) {
            pthread_t t;
            count = asleep = taken = 0;
            pthread_create(&t, NULL, consumer, NULL);
            for (int i = 0; i < ITEMS; i++) {
                while (taken != i || !asleep) { }
                work(way == 3 ? 50000 : 70000);                  // by now it really sleeps, in each row for 70 us
                pthread_mutex_lock(&m);
                count = 1;
                if (way == 3) work(20000);
                double start = now();
                if (way) pthread_cond_signal(&c);
                if (way == 2) work(20000);
                pthread_mutex_unlock(&m);
                if (!way) pthread_cond_signal(&c);
                while (taken != i + 1) { }
                took[way][i] = got - start;
            }
            pthread_join(t, NULL);
            qsort(took[way], ITEMS, sizeof(double), smaller);
            double median = took[way][ITEMS / 2];
            if (!r || median < least[way]) least[way] = median;
        }
    printf("the producer                      from the signal until the sleeper has the item (median, best of %d rounds)\n", ROUNDS);
    for (int way = 0; way < WAYS; way++) printf("%-32s %6.1f us\n", name[way], least[way]);
}
