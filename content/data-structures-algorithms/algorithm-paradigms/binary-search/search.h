// The searches that bench.c measures. All answer "is x in the list?" on n sorted 8-byte keys.
#include <stddef.h>
#include <stdint.h>
typedef uint64_t u64;

// Walk: from the front until a key is large enough.
static int walk(const u64 *a, size_t n, u64 x) {
    size_t i = 0;
    while (i < n && a[i] < x) i++;
    return i < n && a[i] == x;
}

// The textbook loop, with a real branch. The empty asm keeps the compiler from removing it.
static int branchy(const u64 *a, size_t n, u64 x) {
    size_t lo = 0, len = n;                    // the answer lies in lo .. lo + len
    while (len > 0) {
        size_t half = len / 2;
        if (a[lo + half] < x) { lo += half + 1; len -= half + 1; __asm__ volatile(""); }
        else len = half;
    }
    return lo < n && a[lo] == x;
}

// No branch on the data: the comparison becomes a number, and the number moves the finger.
static int branchless(const u64 *a, size_t n, u64 x) {
    const u64 *p = a;
    while (n > 1) {
        size_t half = n / 2;
        p = p[half - 1] < x ? p + half : p;
        n -= half;
    }
    return *p == x;                            // needs n >= 1
}

// The same keys in the order of the looks: b[1] is the middle, b[2] and b[3] are the next two middles.
static int eytzinger(const u64 *b, size_t n, u64 x) {
    size_t k = 1;
    while (k <= n) {
        __builtin_prefetch(b + 16 * k);        // four looks ahead: 16 neighbors on one line of 128 bytes
        k = 2 * k + (b[k] < x);
    }
    k >>= __builtin_ffsll(~k);                 // back to the last yes
    return k > 0 && b[k] == x;
}
static size_t lay_out(const u64 *a, u64 *b, size_t n, size_t i, size_t k) {
    if (k <= n) { i = lay_out(a, b, n, i, 2 * k); b[k] = a[i++]; i = lay_out(a, b, n, i, 2 * k + 1); }
    return i;
}

// Hash table: open addressing, at most half full, 0 = empty.
static inline size_t slot(u64 x, int bits) { return (x * 0x9E3779B97F4A7C15u) >> (64 - bits); }
static void put(u64 *t, int bits, u64 x) {
    size_t s = slot(x, bits), mask = ((size_t)1 << bits) - 1;
    while (t[s]) s = (s + 1) & mask;
    t[s] = x;
}
static int hashed(const u64 *t, int bits, u64 x) {
    size_t s = slot(x, bits), mask = ((size_t)1 << bits) - 1;
    while (t[s] && t[s] != x) s = (s + 1) & mask;
    return t[s] == x;
}

// No branch, but both keys that may come next are fetched ahead.
static int fetching(const u64 *a, size_t n, u64 x) {
    const u64 *p = a;
    while (n > 1) {
        size_t half = n / 2;
        n -= half;
        __builtin_prefetch(p + n / 2 - 1); __builtin_prefetch(p + half + n / 2 - 1);
        p = p[half - 1] < x ? p + half : p;
    }
    return *p == x;
}
