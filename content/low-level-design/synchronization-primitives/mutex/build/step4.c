// Step 4: take the porter's second look away, and let Timur fetch a tea on his way down.
#include <pthread.h>
#include <stdio.h>
#include <string.h>
#include "mutex.h"

static mutex m;
static atomic_int stage;                       // 1 Rahel is in, 2 Timur has turned the tag, 3 Rahel is gone
static int second_look;
static void wait_for(int s) { while (atomic_load(&stage) < s) { } }

static void *timur(void *unused) {
    wait_for(1);
    while (atomic_exchange(&m.word, 2) != 0) {
        atomic_store(&stage, 2);               // on the stairs, and there's tea in the kitchen
        wait_for(3);
        uint32_t expected = second_look ? 2 : atomic_load(&m.word);   // the bug: it agrees with whatever is there
        if (sleep_if(&m.word, expected, 2000000000) < 0 && errno == ETIMEDOUT) {
            printf("Timur slept for 2 seconds, and the word is %u. It hangs.\n", atomic_load(&m.word));
            return unused;
        }
        puts("The porter looks at the hook and sends Timur up again.");
    }
    puts("Timur has the key.");
    unlock(&m);
    return unused;
}

int main(int argc, char **argv) {
    second_look = !(argc > 1 && !strcmp(argv[1], "nolook"));
    pthread_t t;
    pthread_create(&t, NULL, timur, NULL);
    lock(&m);
    atomic_store(&stage, 1);
    wait_for(2);
    unlock(&m);                                // sees the red tag, wakes: nobody sleeps yet
    puts("Rahel hung the key back and called the porter.");
    fflush(stdout);
    atomic_store(&stage, 3);
    pthread_join(t, NULL);
}
