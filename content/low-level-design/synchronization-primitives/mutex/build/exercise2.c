// Exercise 2: a lock with a time limit. Returns 1 with the key, 0 if it took too long.
#include <pthread.h>
#include <stdio.h>
#include <time.h>
#include "mutex.h"

static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }

static int lock_within(mutex *m, double ns) {
    uint32_t seen = 0;
    if (atomic_compare_exchange_strong(&m->word, &seen, 1)) return 1;
    for (double end = now() + ns; atomic_exchange(&m->word, 2) != 0; ) {
        double left = end - now();                 // what's left, not the whole time again
        if (left < 1) return 0;                    // the tag stays red: at worst one call for nothing
        sleep_if(&m->word, 2, (uint64_t)left);
    }
    return 1;
}

int main(void) {
    static mutex m;
    printf("free: %d\n", lock_within(&m, 5e7));
    double start = now();
    int got_it = lock_within(&m, 5e7);
    printf("taken: %d, waited at least 50 ms: %s\n", got_it, now() - start >= 5e7 ? "yes" : "no");
    unlock(&m);
    printf("free again: %d\n", lock_within(&m, 5e7));
}
