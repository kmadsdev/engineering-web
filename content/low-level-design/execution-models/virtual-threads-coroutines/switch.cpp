// Going from one task to another and back, in three ways. Started by switch.py. For Arm processors (Apple silicon, Graviton).
#include <chrono>
#include <coroutine>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <pthread.h>

// --- 1. a switch of our own: save 20 registers, change the stack, load 20 registers
extern "C" void swap(void **save, void *load);
asm(R"(
.globl _swap
.p2align 2
_swap:
    sub  sp, sp, #160
    stp  x19, x20, [sp, #0]
    stp  x21, x22, [sp, #16]
    stp  x23, x24, [sp, #32]
    stp  x25, x26, [sp, #48]
    stp  x27, x28, [sp, #64]
    stp  x29, x30, [sp, #80]
    stp  d8,  d9,  [sp, #96]
    stp  d10, d11, [sp, #112]
    stp  d12, d13, [sp, #128]
    stp  d14, d15, [sp, #144]
    mov  x9, sp
    str  x9, [x0]
    mov  sp, x1
    ldp  x19, x20, [sp, #0]
    ldp  x21, x22, [sp, #16]
    ldp  x23, x24, [sp, #32]
    ldp  x25, x26, [sp, #48]
    ldp  x27, x28, [sp, #64]
    ldp  x29, x30, [sp, #80]
    ldp  d8,  d9,  [sp, #96]
    ldp  d10, d11, [sp, #112]
    ldp  d12, d13, [sp, #128]
    ldp  d14, d15, [sp, #144]
    add  sp, sp, #160
    ret
)");
static void *here, *there;
static volatile long steps;
static void other() {
    for (;;) { steps = steps + 1; swap(&there, here); }
}
static void prepare() {                     // a new stack that looks as if other() had been paused before its first line
    const size_t size = 65536;
    char *top = (char *)aligned_alloc(16, size) + size - 160;
    for (int i = 0; i < 20; i++) ((uint64_t *)top)[i] = 0;
    ((void **)top)[11] = (void *)other;     // x30: where to go on
    there = top;
}

// --- 2. a C++ coroutine
struct Task {
    struct promise_type {
        Task get_return_object() { return {std::coroutine_handle<promise_type>::from_promise(*this)}; }
        std::suspend_always initial_suspend() noexcept { return {}; }
        std::suspend_always final_suspend() noexcept { return {}; }
        void return_void() {}
        void unhandled_exception() { abort(); }
    };
    std::coroutine_handle<promise_type> handle;
};
static Task counter() {
    for (;;) { steps = steps + 1; co_await std::suspend_always{}; }
}

// --- 3. two kernel threads that hand a turn to each other
static pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t changed[2] = {PTHREAD_COND_INITIALIZER, PTHREAD_COND_INITIALIZER};
static int turn;
static long turns;
static void *player(void *arg) {
    int me = (int)(intptr_t)arg;
    pthread_mutex_lock(&lock);
    for (long i = 0; i < turns; i++) {
        while (turn != me) pthread_cond_wait(&changed[me], &lock);
        turn = 1 - me;
        pthread_cond_signal(&changed[1 - me]);
    }
    pthread_mutex_unlock(&lock);
    return nullptr;
}

static __attribute__((noinline)) void step() { steps = steps + 1; }
template <class F> static double ns(long n, F f) {
    auto t0 = std::chrono::steady_clock::now();
    f(n);
    return std::chrono::duration<double, std::nano>(std::chrono::steady_clock::now() - t0).count() / n;
}

int main() {
    prepare();
    Task task = counter();
    void *address = task.handle.address();
    asm volatile("" : "+r"(address));       // the compiler no longer knows which coroutine this is, as in a real scheduler
    auto again = std::coroutine_handle<>::from_address(address);
    double best[4] = {1e9, 1e9, 1e9, 1e9};
    for (int round = 0; round < 9; round++) {
        double t[4];
        t[0] = ns(2000000, [](long n) { for (long i = 0; i < n; i++) step(); });
        t[1] = ns(2000000, [&](long n) { for (long i = 0; i < n; i++) again.resume(); }) / 2;     // there and back are two
        t[2] = ns(2000000, [](long n) { for (long i = 0; i < n; i++) swap(&here, there); }) / 2;
        turns = 20000;
        t[3] = ns(2 * turns, [](long) {
            pthread_t a, b;
            pthread_create(&a, nullptr, player, (void *)0);
            pthread_create(&b, nullptr, player, (void *)1);
            pthread_join(a, nullptr);
            pthread_join(b, nullptr);
        });
        for (int i = 0; i < 4; i++) if (t[i] < best[i]) best[i] = t[i];
    }
    const char *names[] = {"a function call in C", "C++ coroutine", "our own swap", "two kernel threads in C"};
    for (int i = 0; i < 4; i++) printf("%s|%.1f\n", names[i], best[i]);
}
