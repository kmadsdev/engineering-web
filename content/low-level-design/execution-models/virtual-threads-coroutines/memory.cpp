// n paused C++ coroutines. Started by memory.py.
#include <coroutine>
#include <cstdio>
#include <cstdlib>
#include <unistd.h>
#include <vector>

struct Task {
    struct promise_type {
        Task get_return_object() { return {std::coroutine_handle<promise_type>::from_promise(*this)}; }
        std::suspend_never initial_suspend() noexcept { return {}; }
        std::suspend_always final_suspend() noexcept { return {}; }
        void return_void() {}
        void unhandled_exception() { abort(); }
    };
    std::coroutine_handle<promise_type> handle;
};
long done;
Task handler(long page) {
    co_await std::suspend_always{};
    done += page;
}
void report() {
    printf("ready 0\n");
    fflush(stdout);
    char c;
    if (read(0, &c, 1) < 0) exit(1);
}
int main(int, char **argv) {
    long n = atol(argv[1]);
    std::vector<Task> all;
    all.reserve(n + 500);
    for (long i = 0; i < n + 500; i++) all.push_back({nullptr});      // the list itself isn't counted
    for (long i = 0; i < 500; i++) all[i] = handler(i);
    report();
    for (long i = 0; i < n; i++) all[500 + i] = handler(i);
    report();
}
