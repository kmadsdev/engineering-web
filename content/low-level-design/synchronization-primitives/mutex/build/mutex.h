// The three-state mutex: 0 the key hangs there, 1 gone, 2 gone and the tag is red.
#include "porter.h"

typedef struct { _Atomic uint32_t word; } mutex;
static _Atomic long trips;                     // walks down to the porter, for the statistics

static void lock(mutex *m) {
    uint32_t seen = 0;
    if (atomic_compare_exchange_strong_explicit(&m->word, &seen, 1, memory_order_acquire, memory_order_relaxed))
        return;                                // the key hung there: no trip
    while (atomic_exchange_explicit(&m->word, 2, memory_order_acquire) != 0) {   // tag red
        trips++;
        sleep_if(&m->word, 2, 0);              // the porter looks at the hook once more
    }                                          // 0 seen: I have the key, and the tag stays red
}

static void unlock(mutex *m) {
    if (atomic_exchange_explicit(&m->word, 0, memory_order_release) == 2) {      // red?
        trips++;
        wake_one(&m->word);
    }
}
