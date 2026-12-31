// The bytes of a pthread_mutex_t before, during and after a lock, and with somebody asleep.
#include <pthread.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static atomic_int asleep_soon;

static void show(const char *when) {
    unsigned char b[sizeof m]; memcpy(b, &m, sizeof m);
    uint64_t me; pthread_threadid_np(NULL, &me);
    printf("%-34s", when);
    for (size_t i = 0; i < 40; i++) {                          // 40 to 63: reserved
        if (i % 8 == 0) printf(" ");
        int in_owner = 0;                                      // the owner's number differs from run to run: print TT
        for (size_t at = 8; at + 8 <= 40; at += 8) { uint64_t v; memcpy(&v, b + at, 8); if (v == me && i >= at && i < at + 8) in_owner = 1; }
        in_owner ? printf("TT") : printf("%02x", b[i]);
    }
    printf("\n");
}
static void *timur(void *unused) { atomic_store(&asleep_soon, 1); pthread_mutex_lock(&m); pthread_mutex_unlock(&m); return unused; }

int main(void) {
    printf("sizeof(pthread_mutex_t) = %zu\n%-34s 0        8        16       24       32\n", sizeof m, "byte");
    show("never used");
    pthread_mutex_lock(&m);   show("locked");
    pthread_t t; pthread_create(&t, NULL, timur, NULL);
    unsigned char before[sizeof m]; memcpy(before, &m, sizeof m);
    for (int i = 0; i < 2000 && !memcmp(before, &m, sizeof m); i++) usleep(1000);   // until Timur has left his mark
    show("locked, somebody waits");
    pthread_mutex_unlock(&m); pthread_join(t, NULL);
    show("free again");
}
