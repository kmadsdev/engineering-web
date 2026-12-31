// One withdrawal by each of two threads, for ThreadSanitizer. tsan.py builds it and shortens the report.
// xcrun --sdk macosx cc -g -O1 -fsanitize=thread race.c && ./a.out      with -DATOMIC: the same lines, an atomic balance
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#ifdef ATOMIC
static _Atomic long balance = 100;
#else
static long balance = 100;
#endif
static atomic_int looked, paid;        // these two only force the bad order. "relaxed" makes no promise about other data

static void *withdraw(void *paid_before_me) {
    long seen = balance;                                                          // look
    if (seen < 80) return NULL;
    atomic_fetch_add_explicit(&looked, 1, memory_order_relaxed);
    while (atomic_load_explicit(&looked, memory_order_relaxed) < 2) ;             // until both have looked
    while (atomic_load_explicit(&paid, memory_order_relaxed) < *(int *)paid_before_me) ;
    balance = seen - 80;                                                          // act
    atomic_fetch_add_explicit(&paid, 80, memory_order_relaxed);
    return NULL;
}
int main(void) {
    pthread_t caspar, ngozi;
    int first = 0, second = 80;
    pthread_create(&caspar, NULL, withdraw, &first);
    pthread_create(&ngozi, NULL, withdraw, &second);
    pthread_join(caspar, NULL);
    pthread_join(ngozi, NULL);
    printf("paid %d, balance %ld\n", atomic_load(&paid), (long)balance);
}
