// Step 3: the three-state mutex guards two numbers that belong together.
#include <pthread.h>
#include <stdio.h>
#include "mutex.h"

static struct { mutex m; long free, booked; } night = {.free = 400000};   // m guards free and booked

static void *guest(void *rounds) {
    for (long i = 0; i < (long)rounds; i++) {
        lock(&night.m);
        if (night.free > 0) { night.free--; night.booked++; }
        unlock(&night.m);
    }
    return NULL;
}

int main(void) {
    for (long n = 1; n <= 4; n *= 4) {         // 1 thread, then 4
        night.free = 400000; night.booked = 0; trips = 0;
        pthread_t t[4];
        for (long i = 0; i < n; i++) pthread_create(&t[i], NULL, guest, (void *)(400000 / n));
        for (long i = 0; i < n; i++) pthread_join(t[i], NULL);
        printf("%ld thread%s free %ld, booked %ld, word %u, trips to the porter: %s\n", n, n > 1 ? "s:" : ": ",
               night.free, night.booked, night.m.word, trips ? "some" : "none");
    }
}
