// N sleepers and one item at a time: what do signal and broadcast cost?
#include <pthread.h>
#include <stdio.h>
#include <sys/resource.h>
enum { MOST = 64, ITEMS = 200, ROUNDS = 5 };
static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t not_empty = PTHREAD_COND_INITIALIZER, settled = PTHREAD_COND_INITIALIZER;
static int items, asleep, sleepers, stop;
static long wakeups, expected;                                   // expected: so many must have been woken before the next item
static double cpu_us(void) {
    struct rusage u;
    getrusage(RUSAGE_SELF, &u);
    return (u.ru_utime.tv_sec + u.ru_stime.tv_sec) * 1e6 + u.ru_utime.tv_usec + u.ru_stime.tv_usec;
}
static void *consumer(void *arg) {
    pthread_mutex_lock(&m);
    while (!stop) {
        while (!items && !stop) {
            if (++asleep == sleepers && wakeups >= expected) pthread_cond_signal(&settled);
            pthread_cond_wait(&not_empty, &m);
            asleep--; wakeups++;
        }
        if (items) items--;
    }
    pthread_mutex_unlock(&m);
    return arg;
}
static void run(int n, int everybody, double *woken, double *us) {
    pthread_t t[MOST];
    sleepers = n; asleep = items = stop = 0; expected = 0;
    for (int i = 0; i < n; i++) pthread_create(&t[i], NULL, consumer, NULL);
    pthread_mutex_lock(&m);
    while (asleep < n) pthread_cond_wait(&settled, &m);
    wakeups = expected = 0;
    double start = cpu_us();
    for (int i = 0; i < ITEMS; i++) {
        items = 1; expected += everybody ? n : 1;
        if (everybody) { pthread_cond_broadcast(&not_empty); } else { pthread_cond_signal(&not_empty); }
        while (items || asleep < n || wakeups < expected) pthread_cond_wait(&settled, &m);       // until the item is gone and all sleep again
    }
    double took = (cpu_us() - start) / ITEMS;
    if (*us == 0 || took < *us) *us = took;
    *woken = (double)wakeups / ITEMS;
    stop = 1;
    pthread_cond_broadcast(&not_empty);
    pthread_mutex_unlock(&m);
    for (int i = 0; i < n; i++) pthread_join(t[i], NULL);
}
int main(void) {
    double woken[2][7] = {{0}}, us[2][7] = {{0}};
    for (int r = 0; r < ROUNDS; r++)
        for (int k = 0; k < 7; k++)
            for (int e = 0; e < 2; e++) run(1 << k, e, &woken[e][k], &us[e][k]);
    printf("sleepers   signal: woken per item, processor time   broadcast: woken per item, processor time\n");
    for (int k = 0; k < 7; k++)
        printf("%8d   %22.2f %13.1f us   %25.2f %13.1f us\n", 1 << k, woken[0][k], us[0][k], woken[1][k], us[1][k]);
}
