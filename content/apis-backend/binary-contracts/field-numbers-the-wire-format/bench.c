// How long a varint takes. bench.py compiles and starts it.
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <time.h>
enum { N = 1 << 20, ROUNDS = 40 };
static uint8_t buf[N * 10 + 16];
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }

static inline const uint8_t *varint(const uint8_t *p, const uint8_t *end, uint64_t *out) {
    uint64_t v = 0;
    for (int shift = 0; shift < 70; shift += 7) {
        if (p == end) return NULL;                       // the check that a stranger's message needs
        uint8_t b = *p++;
        v |= (uint64_t)(b & 127) << shift;
        if (b < 128) { *out = v; return p; }
    }
    return NULL;
}
static uint64_t rnd = 88172645463325252u;
static uint64_t next(void) { rnd ^= rnd << 13; rnd ^= rnd >> 7; rnd ^= rnd << 17; return rnd; }

static size_t fill(int lo, int hi) {                     // N varints of lo to hi bytes, in random order
    uint8_t *p = buf;
    for (int i = 0; i < N; i++) {
        int len = lo + next() % (hi - lo + 1);
        for (int k = 1; k < len; k++) *p++ = 128 | (next() & 127);
        *p++ = len == 10 ? 1 : 1 + next() % 126;
    }
    return p - buf;
}
static const uint8_t order[] = {
#include "order.inc"
};
static int walk(const uint8_t *p, const uint8_t *end, int inner, uint64_t *sum) {  // the page's order: read each field
    int fields = 0;
    while (p < end) {
        uint64_t tag, v;
        if (!(p = varint(p, end, &tag)) || !(p = varint(p, end, &v))) return -1;
        fields++;
        if ((tag & 7) == 2) {
            if (v > (uint64_t)(end - p)) return -1;
            if (!inner && tag >> 3 >= 5) fields += walk(p, p + v, 1, sum);
            p += v;
        }
        *sum += v;
    }
    return fields;
}
int main(void) {
    struct { const char *name; int lo, hi; } row[] = {{"all of 1 byte", 1, 1}, {"all of 2 bytes", 2, 2}, {"all of 5 bytes", 5, 5},
        {"all of 10 bytes", 10, 10}, {"1 or 2 bytes, mixed", 1, 2}, {"1 to 5 bytes, mixed", 1, 5}};
    uint64_t sum = 0;
    for (int r = 0; r < 6; r++) {
        size_t size = fill(row[r].lo, row[r].hi);
        double best = 1e18;
        for (int k = 0; k < ROUNDS; k++) {
            const uint8_t *p = buf, *end = buf + size;
            double t = now();
            for (int i = 0; i < N; i++) { uint64_t v; p = varint(p, end, &v); sum += v; }
            t = now() - t;
            if (t < best) best = t;
        }
        printf("varints, %-22s%6.2f ns\n", row[r].name, best / N);
    }
    double best = 1e18;
    for (int k = 0; k < ROUNDS; k++) {
        double t = now();
        for (int i = 0; i < N; i++) { uint32_t v; memcpy(&v, buf + 4 * (size_t)i, 4); sum += v; __asm__ volatile("" : "+r"(sum)); }
        t = now() - t;
        if (t < best) best = t;
    }
    printf("fixed32, %-22s%6.2f ns\n", "always 4 bytes", best / N);
    best = 1e18;
    int fields = 0;
    for (int k = 0; k < ROUNDS; k++) {
        double t = now();
        for (int i = 0; i < 20000; i++) { const uint8_t *p = order; __asm__ volatile("" : "+r"(p)); fields = walk(p, p + sizeof order, 0, &sum); }
        t = now() - t;
        if (t < best) best = t;
    }
    printf("the whole order, %2d fields    %6.1f ns\n", fields, best / 20000);
    return sum == 42;
}
