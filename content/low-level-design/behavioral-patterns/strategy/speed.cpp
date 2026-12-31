// One million numbers, sorted with the rule handed over in five ways. Started by speed.py.
#include <algorithm>
#include <chrono>
#include <cstdio>
#include <cstdlib>
#include <random>
#include <vector>
static long asked;
static int by_pointer(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}
static int counted(const void *a, const void *b) { asked++; return by_pointer(a, b); }
static bool less_function(int a, int b) { return a < b; }
__attribute__((noinline)) static bool less_kept(int a, int b) { asm volatile(""); return a < b; }
bool (*volatile chosen)(int, int) = less_function;     // volatile: the compiler can't know which one
#if defined(_LIBCPP_VERSION) && _LIBCPP_VERSION >= 210000 && _LIBCPP_VERSION < 220000
#define MARK 1                                         // control: our own rule with the mark that libc++ looks for
struct Marked { bool operator()(int a, int b) const { return a < b; } };
template <> inline const bool std::__desugars_to_v<std::__less_tag, Marked, int, int> = true;
#endif
int main() {
    const int n = 1000000, rows = 5, rounds = 5;
    std::vector<int> start(n), v, good;
    std::mt19937 random(53);
    for (int &x : start) x = (int)random();
    good = start; std::sort(good.begin(), good.end());
    const char *names[rows] = {"qsort, function pointer", "std::sort, function pointer", "std::sort, lambda never built in",
                               "std::sort, lambda", "std::sort, no rule given"};
    double best[rows]; std::fill(best, best + rows, 1e9);
    for (int round = 0; round < rounds; round++)
        for (int row = 0; row < rows; row++) {
            v = start;
            auto t = std::chrono::steady_clock::now();
            if (row == 0) qsort(v.data(), n, sizeof(int), by_pointer);
            if (row == 1) std::sort(v.begin(), v.end(), chosen);
            if (row == 2) std::sort(v.begin(), v.end(), [](int a, int b) { return less_kept(a, b); });
            if (row == 3) std::sort(v.begin(), v.end(), [](int a, int b) { return a < b; });
            if (row == 4) std::sort(v.begin(), v.end());
            double ms = std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t).count();
            if (v != good) abort();
            best[row] = std::min(best[row], ms);
        }
#ifdef MARK
    double marked = 1e9;
    for (int round = 0; round < rounds; round++) {
        v = start;
        auto t = std::chrono::steady_clock::now();
        std::sort(v.begin(), v.end(), Marked());
        marked = std::min(marked, std::chrono::duration<double, std::milli>(std::chrono::steady_clock::now() - t).count());
        if (v != good) abort();
    }
    printf("control|%.1f|0\n", marked);
#endif
    long calls[rows];                                  // counted afterwards, so that counting costs no time above
    v = start; asked = 0; qsort(v.data(), n, sizeof(int), counted); calls[0] = asked;
    v = start; asked = 0; std::sort(v.begin(), v.end(), [](int a, int b) { asked++; return a < b; });
    calls[1] = calls[2] = calls[3] = asked; calls[4] = 0;
    for (int row = 0; row < rows; row++) printf("%s|%.1f|%ld\n", names[row], best[row], calls[row]);
}
