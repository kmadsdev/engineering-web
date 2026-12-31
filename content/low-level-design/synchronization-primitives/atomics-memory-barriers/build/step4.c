// A board that nobody has to wait for: the sequence lock. One writer, three readers.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>

#define RELAXED memory_order_relaxed
#ifndef MISTAKE
#define MISTAKE 0       /* 1: no second look  2: no fence before it  3: no fence behind the odd number  4: even number relaxed */
#endif
enum { WORDS = 32, READS = 10000000 / 3 + 1 };

static _Alignas(128) atomic_uint number;        /* odd: somebody is writing */
static _Alignas(128) atomic_long board[WORDS];
static _Alignas(128) atomic_int closing;

static void write_board(long value) {
    unsigned n = atomic_load_explicit(&number, RELAXED);                /* only one writer: nobody else changes it */
    atomic_store_explicit(&number, n + 1, RELAXED);
    if (MISTAKE != 3) atomic_thread_fence(memory_order_release);        /* first odd, then the words */
    for (int i = 0; i < WORDS; i++) atomic_store_explicit(&board[i], value, RELAXED);
    atomic_store_explicit(&number, n + 2, MISTAKE == 4 ? RELAXED : memory_order_release);
}
static void read_board(long copy[WORDS]) {
    unsigned before, after;
    do {
        while ((before = atomic_load_explicit(&number, memory_order_acquire)) & 1) ;
        for (int i = 0; i < WORDS; i++) copy[i] = atomic_load_explicit(&board[i], RELAXED);
        if (MISTAKE != 2) atomic_thread_fence(memory_order_acquire);    /* first the words, then the second look */
        after = atomic_load_explicit(&number, RELAXED);
    } while (after != before && MISTAKE != 1);
}
static void *writer(void *unused) {
    for (long value = 1; !atomic_load_explicit(&closing, RELAXED); value++) {
        write_board(value);
        for (int i = 0; i < value * 7919 % 400; i++) __asm__ volatile("nop");       /* rests of many lengths */
    }
    return 0;
}
static void *reader(void *mixed) {
    long copy[WORDS];
    for (int r = 0; r < READS; r++) {
        read_board(copy);
        for (int i = 1; i < WORDS; i++) if (copy[i] != copy[0]) { ++*(long *)mixed; break; }
    }
    return 0;
}
int main(void) {
    pthread_t w, t[3]; long mixed[3] = { 0 };
    pthread_create(&w, 0, writer, 0);
    for (int i = 0; i < 3; i++) pthread_create(&t[i], 0, reader, &mixed[i]);
    for (int i = 0; i < 3; i++) pthread_join(t[i], 0);
    atomic_store_explicit(&closing, 1, RELAXED);
    pthread_join(w, 0);
    long bad = mixed[0] + mixed[1] + mixed[2];
#ifdef COUNT                                    /* for boards.py */
    printf("%ld\n", bad);
#else
    puts(bad ? "WRONG: old and new words mixed in one copy" : "10 million copies, none of them mixed");
#endif
}
