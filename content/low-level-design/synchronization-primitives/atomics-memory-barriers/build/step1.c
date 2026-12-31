// Board 1: a mark for each visitor. Only the sum counts.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>

static atomic_long marks;

static void *member(void *unused) {
    for (int i = 0; i < 100000; i++)
        atomic_fetch_add_explicit(&marks, 1, memory_order_relaxed);
    return 0;
}

int main(void) {
    pthread_t t[8];
    for (int i = 0; i < 8; i++) pthread_create(&t[i], 0, member, 0);
    for (int i = 0; i < 8; i++) pthread_join(t[i], 0);
    printf("%ld marks from 8 members\n", atomic_load_explicit(&marks, memory_order_relaxed));
}
