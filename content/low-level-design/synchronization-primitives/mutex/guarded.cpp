// The compiler checks who holds the lock: clang++ -Wthread-safety -fsyntax-only guarded.cpp
#include <pthread.h>
#define CAPABILITY(x) __attribute__((capability(x)))
#define GUARDED_BY(x) __attribute__((guarded_by(x)))
#define REQUIRES(x)   __attribute__((requires_capability(x)))
#define ACQUIRE()     __attribute__((acquire_capability()))
#define RELEASE()     __attribute__((release_capability()))

class CAPABILITY("mutex") Mutex {
    pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
public:
    void lock() ACQUIRE()   { pthread_mutex_lock(&m); }
    void unlock() RELEASE() { pthread_mutex_unlock(&m); }
};

class Night {
    Mutex mu;
    int free GUARDED_BY(mu) = 40, booked GUARDED_BY(mu) = 0;
    void move_one() REQUIRES(mu) { free--; booked++; }
public:
    bool book() { mu.lock(); bool ok = free > 0; if (ok) move_one(); mu.unlock(); return ok; }
    int beds_left() { return free; }                    // forgot the lock
    bool try_book() { mu.lock(); if (free == 0) return false; move_one(); mu.unlock(); return true; }   // early return
};
