// Look again every so often, or sleep until the signal? Delay of an item, and processor time of the waiting thread.
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
enum { WAYS = 4, ITEMS = 40, ROUNDS = 5 };
static const int pause_us[WAYS] = {0, 100, 1000, 10000};         // 0: condition variable
static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t not_empty = PTHREAD_COND_INITIALIZER;
static int count, way;
static double pushed, delay[WAYS][ITEMS * ROUNDS], cpu[WAYS], waited[WAYS];
static double napped[WAYS]; static long looks[WAYS], naps[WAYS];
static _Atomic int done[WAYS];
static double clock_us(clockid_t c) {
    struct timespec t;
    clock_gettime(c, &t);
    return t.tv_sec * 1e6 + t.tv_nsec / 1e3;
}
static void nap(int us) { nanosleep(&(struct timespec){0, us * 1000L}, NULL); }
static void *consumer(void *arg) {
    double c = clock_us(CLOCK_THREAD_CPUTIME_ID), w = clock_us(CLOCK_MONOTONIC_RAW);
    for (int i = 0; i < ITEMS; i++) {
        pthread_mutex_lock(&m);
        while (looks[way]++, !count) {
            if (way == 0) { pthread_cond_wait(&not_empty, &m); continue; }
            pthread_mutex_unlock(&m);
            double start = clock_us(CLOCK_MONOTONIC_RAW);
            nap(pause_us[way]);
            napped[way] += clock_us(CLOCK_MONOTONIC_RAW) - start; naps[way]++;
            pthread_mutex_lock(&m);
        }
        count = 0;
        delay[way][done[way]++] = clock_us(CLOCK_MONOTONIC_RAW) - pushed;
        pthread_mutex_unlock(&m);
    }
    cpu[way] += clock_us(CLOCK_THREAD_CPUTIME_ID) - c;
    waited[way] += clock_us(CLOCK_MONOTONIC_RAW) - w;
    return arg;
}
static int smaller(const void *a, const void *b) { return *(double *)a < *(double *)b ? -1 : 1; }
int main(void) {
    for (int r = 0; r < ROUNDS; r++)
        for (way = 0; way < WAYS; way++) {
            pthread_t t;
            pthread_create(&t, NULL, consumer, NULL);
            for (int i = 0; i < ITEMS; i++) {
                while (done[way] < r * ITEMS + i) { }            // the last item is gone, the next one comes 0 to 20 ms later
                double next = clock_us(CLOCK_MONOTONIC_RAW) + rand() % 20000;
                while (clock_us(CLOCK_MONOTONIC_RAW) < next) { }
                pthread_mutex_lock(&m);
                count = 1; pushed = clock_us(CLOCK_MONOTONIC_RAW);
                pthread_cond_signal(&not_empty);
                pthread_mutex_unlock(&m);
            }
            pthread_join(t, NULL);
        }
    printf("the waiting thread                looks per item   median delay   processor time per second     per item   a nap really lasts\n");
    for (way = 0; way < WAYS; way++) {
        qsort(delay[way], done[way], sizeof(double), smaller);
        char name[40];
        if (way) snprintf(name, 40, "looks, then naps for %.1f ms", pause_us[way] / 1000.0); else snprintf(name, 40, "condition variable");
        printf("%-32s %15.1f %11.0f us %22.2f ms %9.1f us", name, (double)looks[way] / done[way], delay[way][done[way] / 2],
               cpu[way] / waited[way] * 1000, cpu[way] / done[way]);
        if (way) printf(" %17.2f ms\n", napped[way] / naps[way] / 1000); else puts("                    -");
    }
}
