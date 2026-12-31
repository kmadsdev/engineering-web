// The search tree in the C library of this system: how many comparisons does it need to take n keys? cc -O2 tsearch.c -o tsearch && ./tsearch
#include <search.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
static long long asked;
static int compare(const void *a, const void *b) { asked++; intptr_t x = (intptr_t)a, y = (intptr_t)b; return x < y ? -1 : x > y; }
static uint64_t s = 20; static uint64_t dice(void) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; }
static long long count(int n, int shuffled) {
    intptr_t *key = malloc(sizeof *key * (size_t)n); void *root = NULL;
    for (int i = 0; i < n; i++) key[i] = i + 1;
    if (shuffled) for (int i = n - 1; i > 0; i--) { int j = (int)(dice() % (uint64_t)(i + 1)); intptr_t t = key[i]; key[i] = key[j]; key[j] = t; }
    asked = 0; for (int i = 0; i < n; i++) tsearch((void *)key[i], &root, compare);
    free(key); return asked;
}
int main(void) {
    puts("     keys   comparisons, sorted   comparisons, shuffled");
    for (int n = 1000; n <= 20000; n *= n == 5000 ? 4 : 5) printf("%9d %21lld %23lld\n", n, count(n, 0), count(n, 1));
}
