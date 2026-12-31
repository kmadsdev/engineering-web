// The night porter: sleep while the word still says what I saw, and wake one sleeper.
#include <errno.h>
#include <stdatomic.h>
#include <stdint.h>
#ifdef __APPLE__                               // macOS 14.4 or newer
#include <os/os_sync_wait_on_address.h>
static int sleep_if(_Atomic uint32_t *word, uint32_t seen, uint64_t ns) {   // ns 0: no limit
    return ns ? os_sync_wait_on_address_with_timeout((void *)word, seen, 4, OS_SYNC_WAIT_ON_ADDRESS_NONE,
                                                     OS_CLOCK_MACH_ABSOLUTE_TIME, ns)
              : os_sync_wait_on_address((void *)word, seen, 4, OS_SYNC_WAIT_ON_ADDRESS_NONE);
}
static void wake_one(_Atomic uint32_t *word) {
    os_sync_wake_by_address_any((void *)word, 4, OS_SYNC_WAKE_BY_ADDRESS_NONE);
}
#else                                          // Linux
#include <linux/futex.h>
#include <sys/syscall.h>
#include <time.h>
#include <unistd.h>
static int sleep_if(_Atomic uint32_t *word, uint32_t seen, uint64_t ns) {
    struct timespec limit = {ns / 1000000000, ns % 1000000000};
    return (int)syscall(SYS_futex, word, FUTEX_WAIT_PRIVATE, seen, ns ? &limit : NULL);
}
static void wake_one(_Atomic uint32_t *word) { syscall(SYS_futex, word, FUTEX_WAKE_PRIVATE, 1); }
#endif
