// Exercise 3: "NEW RECORD!" shouted inside the loop and behind it.
#include <assert.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <time.h>
#include <unistd.h>

static _Atomic long board;
static atomic_long written, inside, behind;
static atomic_int stop;

static void write_up(long mine) {
    long seen = atomic_load(&board);
    while (mine > seen) {
        atomic_fetch_add(&inside, 1);                             // wrong: one shout for each try
        if (atomic_compare_exchange_strong(&board, &seen, mine)) {
            atomic_fetch_add(&written, 1);
            atomic_fetch_add(&behind, 1);                         // right: one shout for each record
            return;
        }
    }
}
static void *player(void *unused) {
    while (!atomic_load(&stop)) write_up(atomic_load(&board) + 1);
    return unused;
}
int main(void) {
    pthread_t t[4]; time_t end = time(NULL) + 5;
    for (int i = 0; i < 4; i++) pthread_create(&t[i], NULL, player, NULL);
    while (atomic_load(&inside) - atomic_load(&behind) < 100 && time(NULL) < end) usleep(1000);
    atomic_store(&stop, 1);
    for (int i = 0; i < 4; i++) pthread_join(t[i], NULL);
    assert(behind == written && board == written);
    printf("shouts behind the loop: one for each record. Inside: %s\n",
           inside - behind >= 100 ? "at least 100 for nothing" : "none for nothing in 5 seconds");
}
