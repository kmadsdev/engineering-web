// The same key, but without the order of memory: how many bookings get lost? Two threads, 20 runs each.
#include <pthread.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>
#define LINE __attribute__((aligned(128)))
#define KEEP __asm__ volatile("" ::: "memory")         // the compiler may not move anything, only the processor can

static LINE _Atomic uint32_t hook;
static LINE long booked;                               // on another cache line than the word
static LINE long more[64];
static int ordered;
enum { ROUNDS = 200000 };

static void *guest(void *unused) {
    for (int i = 0; i < ROUNDS; i++) {
        if (ordered) while (atomic_exchange_explicit(&hook, 1, memory_order_acquire)) { }
        else         while (atomic_exchange_explicit(&hook, 1, memory_order_relaxed)) { }
        KEEP; more[(i * 16) % 64]++; booked++; KEEP;
        atomic_store_explicit(&hook, 0, ordered ? memory_order_release : memory_order_relaxed);
    }
    return unused;
}
int main(void) {
    for (ordered = 0; ordered < 2; ordered++) {
        long least = 1e9, most = 0; int wrong = 0;
        for (int run = 0; run < 20; run++) {
            booked = 0; pthread_t a, b;
            pthread_create(&a, NULL, guest, NULL); pthread_create(&b, NULL, guest, NULL);
            pthread_join(a, NULL); pthread_join(b, NULL);
            long lost = 2 * ROUNDS - booked;
            if (lost < least) least = lost;
            if (lost > most) most = lost;
            wrong += lost != 0;
        }
        printf("%s: wrong in %2d of 20 runs, between %ld and %ld of 400,000 bookings lost\n", ordered ? "acquire and release" : "relaxed            ", wrong, least, most);
    }
}
