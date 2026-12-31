// Step 1: a sign on the door. Rahel and Timur both write bookings.
#include <pthread.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>
#include <time.h>

static _Atomic uint32_t sign;                  // 0 free, 1 occupied
static atomic_int inside, most;                // how many are in the section
static long booked;                            // what the lock has to guard

static void enter(void) {
    while (atomic_load(&sign) == 1) { }        // read: is it free?
    atomic_store(&sign, 1);                    // write: now it's occupied
}
static void leave(void) { atomic_store(&sign, 0); }

static void *guest(void *unused) {
    time_t end = time(NULL) + 2;               // gives up after 2 seconds
    while (atomic_load(&most) < 2 && time(NULL) < end)
        for (int i = 0; i < 100000; i++) {
            enter();
            int now = atomic_fetch_add(&inside, 1) + 1;
            if (now > atomic_load(&most)) atomic_store(&most, now);
            booked = booked + 1;
            atomic_fetch_sub(&inside, 1);
            leave();
        }
    return unused;
}

int main(void) {
    pthread_t rahel, timur;
    pthread_create(&rahel, NULL, guest, NULL);
    pthread_create(&timur, NULL, guest, NULL);
    pthread_join(rahel, NULL);
    pthread_join(timur, NULL);
    printf("most guests in the shower at once: %d\n", atomic_load(&most));
}
