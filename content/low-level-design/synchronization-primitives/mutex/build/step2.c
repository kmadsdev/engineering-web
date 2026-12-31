// Step 2: a key on a hook. Looking and taking are one movement.
#include <pthread.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>

static _Atomic uint32_t hook;                  // 0 the key hangs there, 1 it's gone
static long booked;

static void lock(void)   { while (atomic_exchange(&hook, 1) == 1) { } }
static void unlock(void) { atomic_store(&hook, 0); }

static void *guest(void *unused) {
    for (int i = 0; i < 200000; i++) {
        lock();
        booked = booked + 1;                   // read, add, write: safe now
        unlock();
    }
    return unused;
}

int main(void) {
    pthread_t rahel, timur;
    pthread_create(&rahel, NULL, guest, NULL);
    pthread_create(&timur, NULL, guest, NULL);
    pthread_join(rahel, NULL);
    pthread_join(timur, NULL);
    printf("booked %ld of 400000\n", booked);
}
