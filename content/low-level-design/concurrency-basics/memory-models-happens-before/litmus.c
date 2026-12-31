// Two famous tests on real cores: how often does the forbidden result come? Started by litmus.py
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define RX memory_order_relaxed
#define RL memory_order_release
#define AQ memory_order_acquire
#define SC memory_order_seq_cst
#define APART _Alignas(256)                     /* each number has cache lines of its own */
static APART atomic_long box; static APART atomic_long flag; static APART atomic_int done, a; static APART atomic_int b;
static struct { APART atomic_int v; } gate[2];
static struct { APART int seen; } note[2];
static int rounds, test, mode, chain;
static long forbidden;

static inline void meet(int me, int n) {        /* both threads leave here at nearly the same moment */
    atomic_store_explicit(&gate[me].v, n, SC);
    while (atomic_load_explicit(&gate[!me].v, SC) < n) ;
}
/* message passing: one core writes n into the box and then on the flag, without a rest. The other one looks at
   the flag and then into the box. A box that is older than its flag is forbidden */
#define SENDER(W)  for (long n = 1; !atomic_load_explicit(&done, RX); n++) { \
        atomic_store_explicit(&box, n, RX); atomic_store_explicit(&flag, n, W); }
#define RECEIVER(R) for (int n = 0; n < rounds; n++) { \
        long up = atomic_load_explicit(&flag, R); \
        forbidden += atomic_load_explicit(&box, RX) < up; }
/* store buffering: each writes its own number and then looks at the other one, after a pause of `chain` cycles */
#define LADDER(W, R, FENCE) for (int n = 1; n <= rounds; n++) { \
        meet(me, 2 * n - 1); \
        atomic_store_explicit(mine, n, W); FENCE; \
        long wait = n; for (int i = 0; i < chain; i++) __asm__ volatile("eor %0, %0, %1" : "+r"(wait) : "r"(1L)); \
        note[me].seen = atomic_load_explicit(theirs + (wait & 1L << 40), R); \
        meet(me, 2 * n); \
        if (me == 0) forbidden += note[0].seen != n && note[1].seen != n; }

static void *run(void *arg) {
    int me = (int)(long)arg; atomic_int *mine = me ? &b : &a, *theirs = me ? &a : &b;
    if (test == 'm') {
        if (me == 0) { if (mode & 1) SENDER(RL) else SENDER(RX) }
        else         { if (mode & 2) RECEIVER(AQ) else RECEIVER(RX) done = 1; }
    } else if (mode == 0) LADDER(RX, RX, )
    else if (mode == 1) LADDER(RL, AQ, )
    else if (mode == 2) LADDER(SC, SC, )
    else if (mode == 3) LADDER(RX, RX, atomic_thread_fence(SC))
    else LADDER(SC, AQ, )
    return 0;
}
int main(int argc, char **argv) {               /* litmus m|s mode rounds chain */
    if (argc != 5) return 2;
    test = argv[1][0]; mode = atoi(argv[2]); rounds = atoi(argv[3]); chain = atoi(argv[4]);
    pthread_t t[2];
    for (long i = 0; i < 2; i++) pthread_create(&t[i], 0, run, (void *)i);
    for (int i = 0; i < 2; i++) pthread_join(t[i], 0);
    printf("%ld\n", forbidden);
}
