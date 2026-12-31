// The sequence lock with two writers: the one who makes the number odd may write.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>

#define RELAXED memory_order_relaxed
enum { WORDS = 32, READS = 10000000 / 3 + 1 };

static _Alignas(128) atomic_uint number;        /* odd: somebody is writing */
static _Alignas(128) atomic_long board[WORDS];
static _Alignas(128) atomic_int closing;
static _Alignas(128) atomic_long written;

static void write_board(long value) {
    unsigned n = atomic_load_explicit(&number, RELAXED);
    while ((n & 1) || !atomic_compare_exchange_weak_explicit(&number, &n, n + 1, memory_order_acquire, RELAXED))
        n = atomic_load_explicit(&number, RELAXED);                     /* odd: the other one is writing */
    atomic_thread_fence(memory_order_release);
    for (int i = 0; i < WORDS; i++) atomic_store_explicit(&board[i], value, RELAXED);
    atomic_store_explicit(&number, n + 2, memory_order_release);
    atomic_fetch_add_explicit(&written, 1, RELAXED);
}
static void read_board(long copy[WORDS]) {
    unsigned before, after;
    do {
        while ((before = atomic_load_explicit(&number, memory_order_acquire)) & 1) ;
        for (int i = 0; i < WORDS; i++) copy[i] = atomic_load_explicit(&board[i], RELAXED);
        atomic_thread_fence(memory_order_acquire);    /* first the words, then the second look */
        after = atomic_load_explicit(&number, RELAXED);
    } while (after != before);
}
static void *writer(void *first) {
    for (long value = (long)first; !atomic_load_explicit(&closing, RELAXED); value += 2) {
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
    pthread_t w[2], t[3]; long mixed[3] = { 0 };
    for (long i = 0; i < 2; i++) pthread_create(&w[i], 0, writer, (void *)(i + 1));
    for (int i = 0; i < 3; i++) pthread_create(&t[i], 0, reader, &mixed[i]);
    for (int i = 0; i < 3; i++) pthread_join(t[i], 0);
    atomic_store_explicit(&closing, 1, RELAXED);
    for (int i = 0; i < 2; i++) pthread_join(w[i], 0);
    long bad = mixed[0] + mixed[1] + mixed[2];
    puts(bad ? "WRONG: old and new words mixed in one copy" : "10 million copies, none of them mixed");
    puts(atomic_load(&number) == 2 * atomic_load(&written) ? "two steps of the number for each writing" : "WRONG: writers got in each other's way");
}
