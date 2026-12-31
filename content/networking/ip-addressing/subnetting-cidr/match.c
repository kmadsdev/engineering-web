/* The check of Linux (inet_ifa_match), a mask made by shifting, and a loop that times the check. Built by match.py. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

__attribute__((noinline)) uint32_t careless(int length) { return ~((1u << (32 - length)) - 1); }

__attribute__((noinline)) uint32_t linux_way(int length) { return length ? ~((1u << (32 - length)) - 1) : 0; }

__attribute__((noinline)) int ours(uint32_t address, uint32_t own, uint32_t mask) { return !((address ^ own) & mask); }

int main(int argc, char **argv) {
    if (argc > 1) {                                  /* time: every check waits for the one before */
        uint32_t own = 0x0a1406c2, mask = 0xffffffc0, a = 0x0a1406c8;
        double best = 1e9;
        long n = 200000000;
        for (int run = 0; run < 5; run++) {
            struct timespec s, e;
            clock_gettime(CLOCK_MONOTONIC, &s);
            for (long i = 0; i < n; i++) {
                a += !((a ^ own) & mask);
                __asm__("" : "+r"(a), "+r"(own), "+r"(mask));
            }
            clock_gettime(CLOCK_MONOTONIC, &e);
            double ns = ((e.tv_sec - s.tv_sec) * 1e9 + (e.tv_nsec - s.tv_nsec)) / n;
            if (ns < best) best = ns;
        }
        printf("check and one addition: %.2f ns = %.1f cycles at 2.44 GHz\n", best, best * 2.44);
        return a == 1;
    }
    int lengths[] = {26, 1, 0};
    for (int i = 0; i < 3; i++)
        printf("/%-2d  careless %08x   as in Linux %08x\n", lengths[i], careless(lengths[i]), linux_way(lengths[i]));
    return 0;
}
