// The sketch with the sequence word, on a Mac: os_sync_wait_on_address does the futex's work (macOS 14.4 or newer).
#include <os/os_sync_wait_on_address.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <unistd.h>
enum { ITEMS = 100000, TAKERS = 3 };
typedef struct { _Atomic unsigned seq; } cond;
static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static cond egg_there, room_there;
static int eggs, late;                                      // late: the number is read after the unlock
static long eaten;
static void cond_wait(cond *c) {
    unsigned seen = atomic_load(&c->seq);
    pthread_mutex_unlock(&m);
    if (late) { usleep(50); seen = atomic_load(&c->seq); }  // the planted mistake, with a gap that's wide enough
    os_sync_wait_on_address(c, seen, 4, OS_SYNC_WAIT_ON_ADDRESS_NONE);
    pthread_mutex_lock(&m);
}
static void cond_signal(cond *c) { atomic_fetch_add(&c->seq, 1); os_sync_wake_by_address_any(c, 4, OS_SYNC_WAKE_BY_ADDRESS_NONE); }
static void *taker(void *arg) {
    for (;;) {
        pthread_mutex_lock(&m);
        while (!eggs) cond_wait(&egg_there);
        eggs--; eaten++;
        cond_signal(&room_there);
        pthread_mutex_unlock(&m);
    }
    return arg;
}
static void *bringer(void *arg) {
    for (int i = 0; i < ITEMS; i++) {
        pthread_mutex_lock(&m);
        while (eggs) cond_wait(&room_there);
        eggs++;
        cond_signal(&egg_there);
        pthread_mutex_unlock(&m);
    }
    return arg;
}
int main(int argc, char **argv) {
    (void)argv;
    late = argc > 1;
    pthread_t t;
    for (int i = 0; i < TAKERS; i++) pthread_create(&t, NULL, taker, NULL);
    pthread_create(&t, NULL, bringer, NULL);
    long now = 0, before = -1;
    while (now < ITEMS && now != before) {                  // ends when all are eaten, or after a second without an egg
        before = now;
        for (int i = 0; i < 100 && now < ITEMS; i++) { usleep(10000); pthread_mutex_lock(&m); now = eaten; pthread_mutex_unlock(&m); }
    }
    printf("number read %s the unlock: %s\n", late ? "after " : "before", now == ITEMS ? "100,000 eggs eaten" : "nobody moves any more");
}
