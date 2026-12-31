// The memory of a paused C++ coroutine, word by word. Started by frame.py.
#include <coroutine>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <new>

static int asked;
struct Task {
    struct promise_type {
        void *operator new(size_t n) { asked++; last = n; return malloc(n); }
        void operator delete(void *p) { free(p); }
        static size_t last;
        Task get_return_object() { return {std::coroutine_handle<promise_type>::from_promise(*this)}; }
        std::suspend_never initial_suspend() noexcept { return {}; }
        std::suspend_always final_suspend() noexcept { return {}; }
        void return_void() {}
        void unhandled_exception() { abort(); }
    };
    std::coroutine_handle<promise_type> handle;
    Task(std::coroutine_handle<promise_type> h) : handle(h) {}
    Task(const Task &) = delete;
    ~Task() { handle.destroy(); }
};
size_t Task::promise_type::last;

long read_pages;
Task adaeze(long page) {
    long notes = 7;
    co_await std::suspend_always{};                            // asks for the first book
    notes++;
    co_await std::suspend_always{};                            // and for a second one
    read_pages = page + notes;
}
__attribute__((noinline)) long nobody_else_sees_it() {         // starts, goes on twice and ends in here
    Task t = adaeze(118);
    t.handle.resume();
    t.handle.resume();
    return read_pages;
}
__attribute__((noinline)) Task given_away(long page) { return adaeze(page); }   // the box outlives this call

static void show(void *box, const char *when) {
    printf("%s\n", when);
    for (size_t i = 0; i < Task::promise_type::last / 8; i++) printf("  +%-3zu %016llx\n", i * 8, (unsigned long long)((uint64_t *)box)[i]);
}
int main() {
    long sum = nobody_else_sees_it();
    printf("a coroutine that never leaves its caller: result %ld, %d boxes asked for\n", sum, asked);
    Task t = given_away(118);
    void *box = t.handle.address();
    printf("one that is given away: %d box of %zu bytes\n", asked, Task::promise_type::last);
    show(box, "waiting for the first book");
    t.handle.resume();
    show(box, "waiting for the second book");
}
