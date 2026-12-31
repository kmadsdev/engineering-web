// Board 2: "Closing!" Whoever sees the sign stops.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <time.h>

static atomic_long marks;
static atomic_int closing;

static void *member(void *mine) {
    long n = 0;
    while (!atomic_load_explicit(&closing, memory_order_relaxed)) {
        atomic_fetch_add_explicit(&marks, 1, memory_order_relaxed);
        n++;
    }
    *(long *)mine = n;
    return 0;
}

int main(void) {
    pthread_t t[8]; long mine[8], sum = 0;
    for (int i = 0; i < 8; i++) pthread_create(&t[i], 0, member, &mine[i]);
    nanosleep(&(struct timespec){ 0, 50000000 }, 0);                    /* the workshop is open for 50 ms */
    atomic_store_explicit(&closing, 1, memory_order_relaxed);
    for (int i = 0; i < 8; i++) { pthread_join(t[i], 0); sum += mine[i]; }
    puts("all 8 members have stopped");
    puts(sum == marks ? "the marks on the board are the marks they made" : "marks are missing");
}
