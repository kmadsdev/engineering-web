// Three traps of C on the machine at hand. Compiled and started by traps.py
#include <stdio.h>
#include <stdlib.h>
__attribute__((noinline)) unsigned reg(unsigned x, unsigned n) { return x << n; }
__attribute__((noinline)) void lanes(unsigned *restrict r, const unsigned *restrict x, const unsigned *restrict n) {
    for (int i = 0; i < 8; i++) r[i] = x[i] << n[i]; }
int main(int argc, char **argv) {
    (void)argv;
    for (unsigned w = 31; w < 34; w++) {
        unsigned x[8], n[8], r[8];
        for (int i = 0; i < 8; i++) x[i] = argc, n[i] = w;                 // argc is 1
        lanes(r, x, n);
        printf("1 << %u: register %u, vector lane %u\n", w, reg(argc, w), r[0]); }
    signed char byte = (signed char)0xC3;
    printf("byte 0xc3 as signed char: %d, as an index: %#zx\n", byte, (size_t)byte);
    printf("256 cut to signed char: %d, 256 != 0: %d\n", (signed char)(argc * 256), argc * 256 != 0); }
