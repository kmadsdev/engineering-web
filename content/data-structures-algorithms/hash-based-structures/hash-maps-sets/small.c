// When does a scan of an array beat the table? Keys fit in L1. cc -O2 -o small small.c && ./small
#include <stdio.h>
#include <time.h>
#include <pthread.h>
#include "swiss.h"
#define INLINE static inline __attribute__((always_inline))
static u64 key_of(u64 i) { return (i + 1) * 0x9E3779B97F4A7C15u; }
static u64 keys[128], vals[128];
INLINE double run(Table *t, u64 n, int table, int chained) {     // constant arguments: one loop per case
  double best = 1e9;
  for (int rep = 0; rep < 200; rep++) {
    u64 r = hash(88172645463325252u + rep), last, sum = 0;
    double t0 = clock_gettime_nsec_np(CLOCK_UPTIME_RAW);
    for (int k = 0; k < 10000; k++) {
      r ^= r << 13; r ^= r >> 7; r ^= r << 17;
      u64 key = key_of((u64)(((__uint128_t)r * n) >> 64)), v;
      if (table) v = t->slot[find(t, key, &last, 0)].val;
      else { u64 i = 0; while (keys[i] != key) { i++; __asm__("" : "+r"(i)); } v = vals[i]; }
      if (chained) { u64 w = v; __asm__("" : "+r"(w)); r ^= v ^ w; } else sum += v;
    }
    double ns = (clock_gettime_nsec_np(CLOCK_UPTIME_RAW) - t0) / 1e4;
    __asm__("" : : "r"(sum));
    if (ns < best) best = ns;
  }
  return best;
}
int main(void) {
  pthread_set_qos_class_self_np(QOS_CLASS_USER_INTERACTIVE, 0);
  puts("ns per random hit\nkeys   chained: scan  table   independent: scan  table");
  int sizes[] = { 1, 2, 4, 8, 14, 28, 56, 112 };
  for (int s = 0; s < 8; s++) {
    u64 n = sizes[s], slots = 16;
    while (slots * 7 / 8 < n) slots *= 2;
    Table t = table_new(slots);
    for (u64 i = 0; i < n; i++) { keys[i] = key_of(i); vals[i] = i; put_new(&t, keys[i], i); }
    printf("%4llu  %14.1f %6.1f  %17.1f %6.1f\n", n, run(&t, n, 0, 1), run(&t, n, 1, 1), run(&t, n, 0, 0), run(&t, n, 1, 0));
  }
}
