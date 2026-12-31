// Step 2: the loop. One try says what you believe and what you want to make of it.
#include <assert.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>

enum { EVENINGS = 200000 };
static _Atomic long board;
static atomic_long evening;
static atomic_int home, tries;                      // tries: of both players, this evening

static int write_up(long mine) {                    // 1: I wrote it. 0: somebody was better
    long seen = atomic_load(&board);                // look
    while (mine > seen) {                           // think
        atomic_fetch_add(&tries, 1);
        if (atomic_compare_exchange_strong(&board, &seen, mine)) return 1;     // try
    }                                               // it failed, and `seen` holds what's really there
    return 0;
}
static void *player(void *score) {
    for (long day = 1; day <= EVENINGS; day++) {
        while (atomic_load(&evening) != day) { }
        write_up((long)score);
        atomic_fetch_add(&home, 1);
    }
    return NULL;
}
int main(void) {
    pthread_t baran, jovan;
    pthread_create(&baran, NULL, player, (void *)75);
    pthread_create(&jovan, NULL, player, (void *)90);
    for (long day = 1; day <= EVENINGS; day++) {
        atomic_store(&board, 70); atomic_store(&home, 0); atomic_store(&tries, 0);
        atomic_store(&evening, day);
        while (atomic_load(&home) < 2) { }
        assert(atomic_load(&board) == 90);
        assert(atomic_load(&tries) >= 1 && atomic_load(&tries) <= 3);
    }
    pthread_join(baran, NULL); pthread_join(jovan, NULL);
    printf("%d evenings, and each one ended at 90 after one to three tries\n", EVENINGS);
}
