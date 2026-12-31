// Am I alone? If the board says 1, the table is Dorota's without a mark of her own.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#ifndef LOOK
#define LOOK acquire
#endif
#define JOIN(a, b) a##b
#define ORDER(word) JOIN(memory_order_, word)
#define RELAXED memory_order_relaxed
enum { LINES = 4, ROUNDS = 1000000 };
static _Alignas(128) atomic_int inside;
static struct { _Alignas(128) atomic_long v; } table[LINES], gate[2];
static long old_look;

static void meet(int me, long n) { atomic_store(&gate[me].v, n); while (atomic_load(&gate[!me].v) < n) ; }

static int alone(atomic_int *board) { return atomic_load_explicit(board, ORDER(LOOK)) == 1; }

static void *member(void *arg) {
    int me = (int)(long)arg;                    /* 0 is Kerem, 1 is Dorota */
    for (long n = 1; n <= ROUNDS; n++) {
        if (me == 1) {
            atomic_store(&inside, 2);
            for (int i = 0; i < LINES; i++) atomic_store_explicit(&table[i].v, -n, RELAXED);
        }
        meet(me, 2 * n);
        if (me == 0) {
            for (int i = 0; i < n * 7919 % 800; i++) __asm__ volatile("nop");
            for (int i = 0; i < LINES; i++) atomic_store_explicit(&table[i].v, n, RELAXED);
            atomic_fetch_sub_explicit(&inside, 1, memory_order_release);
        } else {
            int zero = 0, yes = 1;              /* the board's place becomes known late, as behind a pointer */
            __asm__ volatile("" : "+r"(zero), "+r"(yes));
            for (int i = 0; i < 120; i++) zero /= yes;
            if (alone(&inside + zero)) {        /* mostly true, so her core bets on it and looks early */
                int old = 0;
                for (int i = LINES - 1; i >= 0; i--) old |= atomic_load_explicit(&table[i].v, RELAXED) != n;
                old_look += old;
            }
        }
        meet(me, 2 * n + 1);
    }
    return 0;
}
int main(void) {
    pthread_t t[2];
    for (long i = 0; i < 2; i++) pthread_create(&t[i], 0, member, (void *)i);
    for (int i = 0; i < 2; i++) pthread_join(t[i], 0);
#ifdef COUNT                                    /* for boards.py */
    printf("%ld\n", old_look);
#else
    puts(old_look ? "WRONG: alone, but with an old look at the table" : "alone, and the table is always cleared");
#endif
}
