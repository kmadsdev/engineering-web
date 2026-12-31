// What a lock costs when nobody else wants it. Rows take turns, the fastest of 200 short rounds counts.
#include <os/lock.h>
#include "locks.h"

static long volatile balance;
static os_unfair_lock unfair = OS_UNFAIR_LOCK_INIT;
static pthread_rwlock_t readers = PTHREAD_RWLOCK_INITIALIZER;
static LINE _Atomic uint32_t word;
enum { N = 5000, ROUNDS = 200, ROWS = 9 };
#define TIME(row, count, ...) { double t = now_ns(); for (int i = 0; i < count; i++) { __VA_ARGS__; } \
                                t = (now_ns() - t) / count; if (t < best[row]) best[row] = t; }

int main(void) {
    const char *name[ROWS] = {"balance++ without a lock", "+ one atomic exchange", "+ spin lock", "+ three-state mutex",
        "+ os_unfair_lock", "+ pthread_mutex_t", "+ pthread_rwlock_t, for reading", "wake when nobody sleeps", "sleep when the word has changed"};
    double best[ROWS]; for (int i = 0; i < ROWS; i++) best[i] = 1e9;
    for (int r = 0; r < ROUNDS; r++) {
        TIME(0, N, balance++)
        TIME(1, N, atomic_exchange_explicit(&word, 1, memory_order_acquire); balance++)
        TIME(2, N, spin_lock(); balance++; spin_unlock())
        TIME(3, N, three_lock(); balance++; three_unlock())
        TIME(4, N, os_unfair_lock_lock(&unfair); balance++; os_unfair_lock_unlock(&unfair))
        TIME(5, N, system_lock(); balance++; system_unlock())
        TIME(6, N, pthread_rwlock_rdlock(&readers); balance++; pthread_rwlock_unlock(&readers))
        TIME(7, 200, wake_one(&word))
        TIME(8, 200, sleep_if(&word, 77, 0))
    }
    printf("one thread, nobody else                 ns   cycles\n");
    for (int i = 0; i < ROWS; i++) printf("%-32s %9.1f %8.0f\n", name[i], best[i], best[i] / 0.41);
}
