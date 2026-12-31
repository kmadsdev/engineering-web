// Step 1: look, then write. Baran has 75, Jovan has 90, and the board says 70.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <time.h>

static _Atomic long board;
static atomic_long evening;                         // both players wait for the same evening to begin
static atomic_int home;                             // how many have gone home

static void write_up(long mine) {
    long seen = atomic_load(&board);                // look
    if (mine > seen) atomic_store(&board, mine);    // write
}
static void *player(void *score) {
    for (long day = 1; ; day++) {
        long now;
        while ((now = atomic_load(&evening)) != day) if (now < 0) return NULL;
        write_up((long)score);
        atomic_fetch_add(&home, 1);
    }
}
int main(void) {
    pthread_t baran, jovan;
    pthread_create(&baran, NULL, player, (void *)75);
    pthread_create(&jovan, NULL, player, (void *)90);
    long lost = 0; time_t end = time(NULL) + 5;     // gives up after 5 seconds
    for (long day = 1; lost < 100 && time(NULL) < end; day++) {
        atomic_store(&board, 70); atomic_store(&home, 0);
        atomic_store(&evening, day);
        while (atomic_load(&home) < 2) { }
        if (atomic_load(&board) == 75) lost++;
    }
    atomic_store(&evening, -1);
    pthread_join(baran, NULL); pthread_join(jovan, NULL);
    printf("evenings that ended at 75, with the 90 gone: %ld, then I stopped\n", lost);
}
