// Step 3: eight pads. Everybody counts games on a pad of their own, and the owner adds them up.
#include <assert.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>

enum { PLAYERS = 8, GAMES = 100000 };
static struct { _Alignas(128) atomic_long games; } pad[PLAYERS];     // one cache line each, or they fight again

static void *player(void *number) {
    for (int i = 0; i < GAMES; i++) atomic_fetch_add_explicit(&pad[(long)number].games, 1, memory_order_relaxed);
    return NULL;
}
static long sum(void) {                                              // one pad after the other
    long total = 0;
    for (int i = 0; i < PLAYERS; i++) total += atomic_load(&pad[i].games);
    return total;
}
int main(void) {
    pthread_t t[PLAYERS];
    for (long i = 0; i < PLAYERS; i++) pthread_create(&t[i], NULL, player, (void *)i);
    long early = sum(), later = sum();                               // while they write: some number on the way
    assert(0 <= early && early <= later && later <= PLAYERS * GAMES);
    for (int i = 0; i < PLAYERS; i++) pthread_join(t[i], NULL);
    printf("after closing time: %ld games on %d pads, %zu bytes for 8 numbers of 8 bytes\n", sum(), PLAYERS, sizeof pad);
}
