// Cost of one clock read on macOS (arm64), and the largest unit each clock counts in.
// Build and run: python3 bench.py
#include <mach/mach_time.h>
#include <stdint.h>
#include <stdio.h>
#include <time.h>
#define N 2000000
static double cost(clockid_t id) {
    double best = 1e9; uint64_t sink = 0;
    for (int r = 0; r < 5; r++) {
        uint64_t a = clock_gettime_nsec_np(CLOCK_UPTIME_RAW);
        for (int i = 0; i < N; i++) sink += clock_gettime_nsec_np(id);
        double d = (double)(clock_gettime_nsec_np(CLOCK_UPTIME_RAW) - a) / N;
        if (d < best) best = d;
    }
    __asm__ volatile("" :: "r"(sink)); return best;
}
static uint64_t smallest(clockid_t id) {              // smallest step between two different readings
    uint64_t best = ~0ull;
    for (int i = 0; i < 200000; i++) {
        uint64_t a = clock_gettime_nsec_np(id), b;
        while ((b = clock_gettime_nsec_np(id)) == a) {}
        if (b > a && b - a < best) best = b - a;
    }
    return best;
}
int main(void) {
    struct { const char *n; clockid_t id; } c[] = {{"CLOCK_REALTIME", CLOCK_REALTIME}, {"CLOCK_MONOTONIC", CLOCK_MONOTONIC},
        {"CLOCK_MONOTONIC_RAW", CLOCK_MONOTONIC_RAW}, {"CLOCK_UPTIME_RAW", CLOCK_UPTIME_RAW}};
    mach_timebase_info_data_t t; mach_timebase_info(&t);
    printf("one tick = %u/%u ns = %.1f ns\n", t.numer, t.denom, (double)t.numer / t.denom);
    for (int i = 0; i < 4; i++)
        printf("%-20s %5.1f ns per read, smallest step %4llu ns\n", c[i].n, cost(c[i].id), smallest(c[i].id));
}
