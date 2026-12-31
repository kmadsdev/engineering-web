// Five locks with one interface, for alone.c and crowd.c. The three-state lock is the one of build/mutex.h without its counter.
#include <pthread.h>
#include <stdio.h>
#include <string.h>
#include <time.h>
#include <unistd.h>
#include "build/porter.h"

#define LINE __attribute__((aligned(128)))
static double now_ns(void) { struct timespec t; clock_gettime(CLOCK_UPTIME_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }

static LINE _Atomic uint32_t spin_word, three_word;
static LINE pthread_mutex_t system_mutex = PTHREAD_MUTEX_INITIALIZER;
static LINE _Atomic uint32_t next_ticket;                       // the queue lock: strictly in order of arrival
static LINE struct { _Atomic uint32_t turn; char gap[124]; } place[16];
static LINE uint32_t my_ticket;                                 // written by the owner only

static inline void spin_lock(void) {
    while (atomic_exchange_explicit(&spin_word, 1, memory_order_acquire))
        while (atomic_load_explicit(&spin_word, memory_order_relaxed)) __asm__ volatile("yield");
}
static inline void spin_unlock(void) { atomic_store_explicit(&spin_word, 0, memory_order_release); }

static inline void three_lock(void) {
    uint32_t seen = 0;
    if (atomic_compare_exchange_strong_explicit(&three_word, &seen, 1, memory_order_acquire, memory_order_relaxed)) return;
    while (atomic_exchange_explicit(&three_word, 2, memory_order_acquire)) sleep_if(&three_word, 2, 0);
}
static inline void three_unlock(void) {
    if (atomic_exchange_explicit(&three_word, 0, memory_order_release) == 2) wake_one(&three_word);
}

static inline void system_lock(void) { pthread_mutex_lock(&system_mutex); }
static inline void system_unlock(void) { pthread_mutex_unlock(&system_mutex); }

static inline void queue_lock(void) {                           // needs at most 16 threads
    uint32_t mine = atomic_fetch_add(&next_ticket, 1), seen;
    while ((seen = atomic_load(&place[mine % 16].turn)) != mine) sleep_if(&place[mine % 16].turn, seen, 0);
    my_ticket = mine;
}
static inline void awake_lock(void) {                           // the control: the same queue, but nobody sleeps
    uint32_t mine = atomic_fetch_add(&next_ticket, 1);
    while (atomic_load(&place[mine % 16].turn) != mine) __asm__ volatile("yield");
    my_ticket = mine;
}
static inline void awake_unlock(void) { atomic_store(&place[(my_ticket + 1) % 16].turn, my_ticket + 1); }
static inline void queue_unlock(void) {                         // hands the lock to the next ticket, there or not
    uint32_t next = my_ticket + 1;
    atomic_store(&place[next % 16].turn, next);
    if (atomic_load(&next_ticket) != next) wake_one(&place[next % 16].turn);
}
