// How long does a function call take? Built and started by call_cost.py. Alone: cc -O2 call.c -o call && ./call
#include <stdio.h>
#include <time.h>
static int left[4] = {1 << 30, 1 << 30, 1 << 30, 1 << 30};
__attribute__((noinline)) int reserve(long item, int quantity) { left[item & 3] -= quantity; return left[item & 3] >= 0; }
int main(void) {
    struct timespec a, b; long n = 400000000, ok = 0;
    clock_gettime(CLOCK_MONOTONIC, &a);
    for (long i = 0; i < n; i++) ok += reserve(31007 + i, 1);
    clock_gettime(CLOCK_MONOTONIC, &b);
    printf("%.2f\n", ((b.tv_sec - a.tv_sec) * 1e9 + (b.tv_nsec - a.tv_nsec)) / n);
    return ok == 0;
}
