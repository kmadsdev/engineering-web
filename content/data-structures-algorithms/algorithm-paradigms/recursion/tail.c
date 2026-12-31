// A tail call in C: is the last call of walk() a call or a jump? stops.py compiles it with and without optimization.
#include <stdio.h>
__attribute__((noinline)) unsigned long walk(unsigned long n, unsigned long sum) {
    if (n == 0) return sum;
    return walk(n - 1, sum * 31 + n);                    // nothing is left to do after this call
}
int main(void) { printf("%lu\n", walk(10000000, 0)); }
