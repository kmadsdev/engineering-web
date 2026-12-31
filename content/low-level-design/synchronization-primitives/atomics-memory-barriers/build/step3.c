// Board 3: how many are still inside? The one who makes it zero clears up and gives the key away.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>

#ifndef WORD
#define WORD release                                            /* finish your work BEFORE your mark */
#define LOOK_ROUND atomic_thread_fence(memory_order_acquire)    /* and the last one looks AFTER the zero */
#else
#define LOOK_ROUND (void)0                                      /* a word of your choice, and nothing else */
#endif
#define JOIN(a, b) a##b
#define ORDER(word) JOIN(memory_order_, word)
#define RELAXED memory_order_relaxed
#ifndef ROUNDS
#define ROUNDS 1000000
#endif
enum { LINES = 32 };                            /* 32 lines of 128 bytes: a buffer of 4 KB */

static _Alignas(128) atomic_int inside;
static struct { _Alignas(128) atomic_long v; } table[LINES], gate[2];
static long given_away, old_look, burn_mark, miscount;      /* touched by one thread at a time, between two meetings */

static void meet(int me, long n) {              /* both go on when both are here */
    atomic_store(&gate[me].v, n);
    while (atomic_load(&gate[!me].v) < n) ;
}
static void put(long value) {
    for (int i = 0; i < LINES; i++) atomic_store_explicit(&table[i].v, value, RELAXED);
}
static int all(long value) {
    int same = 1;
    for (int i = LINES - 1; i >= 0; i--) same &= atomic_load_explicit(&table[i].v, RELAXED) == value;
    return same;
}
static int leave(int one, long clean, long next) {     /* 1 if I was the last */
    if (atomic_fetch_sub_explicit(&inside, one, ORDER(WORD)) != 1) return 0;
    LOOK_ROUND;
    if (!all(clean)) old_look++;                /* I see a table that isn't cleared */
    put(next);                                  /* the table belongs to somebody else now */
    given_away++;
    return 1;
}
static void *member(void *arg) {
    int me = (int)(long)arg;                    /* 0 is Kerem, 1 is Dorota */
    for (long n = 1; n <= ROUNDS; n++) {
        long hot = 3 * n, clean = 3 * n + 1, next = 3 * n + 2;
        if (me == 1) { atomic_store(&inside, 2); put(hot); }
        meet(me, 4 * n);
        if (me == 0) atomic_fetch_add_explicit(&inside, 0, RELAXED);                     /* Kerem's core holds the board */
        meet(me, 4 * n + 1);
        int one = 1, yes = 1;                                           /* nobody comes on the dot */
        for (int i = 0; i < n * (me ? 7919 : 7901) % 800; i++) __asm__ volatile("nop");
        __asm__ volatile("" : "+r"(one), "+r"(yes));                    /* the compiler doesn't know that both are 1 */
        for (int i = 0; i < me * 100; i++) one /= yes;                  /* Dorota's mark is slow, her eyes aren't */
        if (me == 0) put(clean);                                        /* the iron goes off the table */
        leave(one, clean, next);
        meet(me, 4 * n + 2);
        if (me == 1 && !all(next)) burn_mark++;                         /* somebody wrote after the handover */
        if (me == 1 && atomic_load(&inside)) miscount++;                /* the board doesn't end at zero */
        meet(me, 4 * n + 3);
    }
    return 0;
}
int main(void) {
    pthread_t t[2];
    for (long i = 0; i < 2; i++) pthread_create(&t[i], 0, member, (void *)i);
    for (int i = 0; i < 2; i++) pthread_join(t[i], 0);
#ifdef COUNT                                    /* for boards.py */
    printf("%ld %ld %ld\n", miscount ? -1 : given_away, old_look, burn_mark);
#else
    puts(given_away == ROUNDS && !miscount ? "table given away exactly once in each round, and the board ends at 0" : "WRONG: the count of the members isn't right");
    puts(old_look ? "WRONG: the last one saw an old table" : "the last one always saw a cleared table");
    puts(burn_mark ? "WRONG: somebody wrote after the handover" : "nobody wrote after the handover");
#endif
}
