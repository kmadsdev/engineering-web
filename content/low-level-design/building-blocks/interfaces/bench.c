// Time of one call, inlined, direct and through a table, and of copying one avatar. Started by bench.py.
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <time.h>
enum { CALLS = 200000, ROUNDS = 500, BLOB = 18000, MANY = 65536 };
typedef struct { long (*size)(void *self, long x); long (*put)(void *self, long x); } Table;
typedef struct { const Table *table; void *data; } Store;
#define BARRIER(x) __asm__ volatile("" : "+r"(x))
static inline long body(void *self, long x) { return x + *(long *)self; }
__attribute__((noinline)) static long size_direct(void *self, long x) { return body(self, x); }
static long size_a(void *self, long x) { return body(self, x); }
static long size_b(void *self, long x) { return body(self, x) + 1; }
static long size_c(void *self, long x) { return body(self, x) + 2; }
static char from[BLOB], to[BLOB];
static Store sorted[MANY], mixed[MANY];
static double now(void) { struct timespec t; clock_gettime(CLOCK_UPTIME_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
int main(void) {
    static const Table a = { size_a, 0 }, b = { size_b, 0 }, c = { size_c, 0 };
    static long one = 1;
    const Table *kinds[3] = { &a, &b, &c };
    uint32_t dice = 42;
    for (int i = 0; i < MANY; i++) {                    // the same three kinds, once in blocks and once in random order
        dice ^= dice << 13; dice ^= dice >> 17; dice ^= dice << 5;
        sorted[i] = (Store){ kinds[i * 3L / MANY], &one }; mixed[i] = (Store){ kinds[dice % 3], &one };
    }
    Store volatile hidden[2] = { { &a, &one }, { &b, &one } };
    void *(*volatile copy)(void *, const void *, size_t) = memcpy;
    double best[7]; for (int i = 0; i < 7; i++) best[i] = 1e30;
    volatile long sink;
    for (int r = 0; r < ROUNDS; r++) for (int way = 0; way < 7; way++) {
        long x = r; Store s = { hidden[r & 1].table, hidden[r & 1].data };
        int calls = way == 6 ? 200 : CALLS;
        double start = now();
        if (way == 0) for (int i = 0; i < CALLS; i++) { x += 1; BARRIER(x); }                     // the clock: 1 cycle each
        if (way == 1) for (int i = 0; i < CALLS; i++) { x = body(s.data, x); BARRIER(x); }
        if (way == 2) for (int i = 0; i < CALLS; i++) { x = size_direct(s.data, x); BARRIER(x); }
        if (way == 3) for (int i = 0; i < CALLS; i++) { BARRIER(s.table); x = s.table->size(s.data, x); BARRIER(x); }
        if (way == 4) for (int i = 0; i < CALLS; i++) { Store t = sorted[i % MANY]; x = t.table->size(t.data, x); BARRIER(x); }
        if (way == 5) for (int i = 0; i < CALLS; i++) { Store t = mixed[i % MANY]; x = t.table->size(t.data, x); BARRIER(x); }
        if (way == 6) for (int i = 0; i < 200; i++) { from[i] = (char)x; copy(to, from, BLOB); x += to[i]; }
        double t = (now() - start) / calls;
        sink = x;
        if (t < best[way]) best[way] = t;
    }
    (void)sink;
    const char *names[] = { "one addition", "inlined away", "direct call", "through a table", "3 kinds, sorted", "3 kinds, mixed", "copy of 18 KB" };
    for (int i = 0; i < 7; i++) printf("%-16s%8.2f ns\n", names[i], best[i]);
}
