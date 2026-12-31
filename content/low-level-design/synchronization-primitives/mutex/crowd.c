// Several threads want one lock. Run: crowd threads | length | handover
#include <stdlib.h>
#include "locks.h"

enum { LOCKS = 5, MOST = 10 };
static const char *name[LOCKS] = {"spin", "three-state", "pthread", "queue", "queue, awake"};
static void (*lock_of[LOCKS])(void) = {spin_lock, three_lock, system_lock, queue_lock, awake_lock};
static void (*unlock_of[LOCKS])(void) = {spin_unlock, three_unlock, system_unlock, queue_unlock, awake_unlock};

enum { STEPS_PER_100_NS = 244 };                               // one step takes one cycle, and this computer runs at 2.44 GHz
static void work(double ns) { for (long i = (long)(ns * STEPS_PER_100_NS / 100); i > 0; i--) __asm__ volatile("" : "+r"(i)); }

static LINE atomic_int go;                                     // 0 wait, 1 run, 2 stop
static LINE struct { long locked, changes; int last; } guarded; // written with the lock held
static int which; static double inside, outside;

static void *guest(void *number) {
    while (!atomic_load(&go)) { }
    while (atomic_load_explicit(&go, memory_order_relaxed) == 1) {
        lock_of[which]();
        work(inside);
        guarded.locked++;
        if (guarded.last != (int)(long)number) { guarded.changes++; guarded.last = (int)(long)number; }
        unlock_of[which]();
        if (outside) work(outside);
    }
    return NULL;
}
static double round_of(int threads, double ms) {               // thousand locks per second
    pthread_t t[MOST];
    atomic_store(&go, 0); guarded.locked = guarded.changes = 0; guarded.last = -1;
    for (long i = 0; i < threads; i++) pthread_create(&t[i], NULL, guest, (void *)i);
    double start = now_ns(); atomic_store(&go, 1);
    usleep((useconds_t)(ms * 1000));
    atomic_store(&go, 2);
    for (int i = 0; i < threads; i++) pthread_join(t[i], NULL);
    return guarded.locked / (now_ns() - start) * 1e6;
}

static _Atomic uint32_t LINE ball; static int sleeping; enum { THROWS = 400 };
static double arrived[THROWS]; static _Atomic uint32_t LINE caught;
static void *partner(void *unused) {
    for (uint32_t i = 0; i < THROWS; i++) {
        while (atomic_load(&ball) == i) if (sleeping) sleep_if(&ball, i, 0);
        arrived[i] = now_ns();
        atomic_store(&caught, i + 1);
    }
    return unused;
}
static int smaller(const void *a, const void *b) { return *(double *)a < *(double *)b ? -1 : 1; }
static void handover(double pause, const char *what) {                    // ns from the change of the word until the other thread runs
    pthread_t t; double took[THROWS];
    atomic_store(&ball, 0); atomic_store(&caught, 0); pthread_create(&t, NULL, partner, NULL);
    for (uint32_t i = 0; i < THROWS; i++) {
        while (atomic_load(&caught) != i) { }
        work(pause);                                           // by now the partner sleeps, if it may
        double start = now_ns();
        atomic_store(&ball, i + 1); if (sleeping) wake_one(&ball);
        while (atomic_load(&caught) != i + 1) { }
        took[i] = arrived[i] - start;
    }
    pthread_join(t, NULL);
    qsort(took, THROWS, sizeof took[0], smaller);
    printf("the other thread %s: fastest %5.0f ns, median %5.0f ns, 9 of 10 within %5.0f ns\n", what, took[0], took[THROWS / 2], took[THROWS * 9 / 10]);
}

int main(int argc, char **argv) {
    const char *mode = argc > 1 ? argv[1] : "threads";
    for (double t = now_ns(); now_ns() - t < 2e8; ) work(1000);  // warm up
    if (!strcmp(mode, "handover")) {
        handover(5000, "is awake         "); sleeping = 1; handover(50000, "slept for 50 us  ");
        return 0;
    }
    int by_length = !strcmp(mode, "length");
    int threads[] = {1, 2, 4, 6, 8, 10}; double length[] = {100, 300, 1000, 3000, 10000, 30000};
    double best[6][LOCKS] = {{0}}, runs[6][LOCKS] = {{0}};
    for (int r = 0; r < 16; r++) for (int i = 0; i < 6; i++) for (which = 0; which < LOCKS; which++) {
        inside = by_length ? length[i] : 100; outside = by_length ? 0 : 400;
        double rate = round_of(by_length ? 8 : threads[i], 12);
        if (rate > best[i][which]) { best[i][which] = rate; runs[i][which] = (double)guarded.locked / (guarded.changes ? guarded.changes : 1); }
    }
    printf(by_length ? "8 threads, nothing between two turns. Thousand locks a second, in brackets: turns in a row of one thread, at most 999\nns inside  limit"
                     : "100 ns inside, 400 ns between two turns. Thousand locks a second, in brackets: turns in a row of one thread, at most 999\n  threads  limit");
    for (int k = 0; k < LOCKS; k++) printf("%16s", name[k]);
    for (int i = 0; i < 6; i++) {
        double limit = by_length ? 1e6 / length[i] : threads[i] * 2000 < 10000 ? threads[i] * 2000 : 10000;
        printf("\n%9.0f %6.0f", by_length ? length[i] : threads[i], limit);
        for (int k = 0; k < LOCKS; k++) {
            char turns[16]; snprintf(turns, 16, "(%.0f)", runs[i][k] > 999 ? 999 : runs[i][k]);   // 999 stands for 999 or more
            printf("%9.0f %6s", best[i][k], turns);
        }
    }
    printf("\n");
    if (by_length) {
        printf("queue, ns per turn beyond the time inside:");
        for (int i = 0; i < 6; i++) printf(" %.0f", 1e6 / best[i][3] - length[i]);
        printf("\n");
    }
}
