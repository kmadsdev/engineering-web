// Two locks with a declared order. Only checked by the compiler, never run. Used by levels.py.
#define CAN_LOCK __attribute__((capability("mutex")))
#define TAKES __attribute__((acquire_capability()))
#define GIVES __attribute__((release_capability()))
#define ACQUIRED_BEFORE(x) __attribute__((acquired_before(x)))

struct CAN_LOCK Mutex { void lock() TAKES; void unlock() GIVES; };

struct Bank {
    Mutex accounts ACQUIRED_BEFORE(journal);
    Mutex journal;
    void transfer() { accounts.lock(); journal.lock(); journal.unlock(); accounts.unlock(); }
    void report()   { journal.lock(); accounts.lock(); accounts.unlock(); journal.unlock(); }
};
