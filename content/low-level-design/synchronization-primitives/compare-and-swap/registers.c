// One casal that succeeds and one that fails, with the registers before and after.
#include <stdio.h>
#ifndef __aarch64__
int main(void) { puts("This program needs an Arm processor: it shows the registers of casal."); }
#else
static _Alignas(128) long board;
static void attempt(const char *who, long believed, long wanted) {
    long before = board; register long x9 __asm__("x9") = believed; register long x1 __asm__("x1") = wanted;
    __asm__ volatile("casal x9, x1, [%2]" : "+r"(x9) : "r"(x1), "r"(&board) : "memory");
    long after = x9;
    printf("%-6s before   %4ld %4ld %7ld\n       after    %4ld %4ld %7ld   %s\n", who, believed, wanted, before,
           after, wanted, board, after == believed ? "x9 is what he believed: done" : "x9 is something else: failed");
}
int main(void) {
    board = 70;
    puts("casal x9, x1, [x0]\n                  x9   x1   board");
    attempt("Baran", 70, 75);
    attempt("Jovan", 70, 90);
    attempt("Jovan", 75, 90);
}
#endif
