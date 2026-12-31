// The same random hits twice: each waits for the one before it, or all are independent. cc -O2 -o batch batch.c && ./batch
#include <stdio.h>
#include <time.h>
#include <pthread.h>
#include "swiss.h"
static u64 key_of(u64 i) { return (i + 1) * 0x9E3779B97F4A7C15u; }
static inline u64 zero(u64 v) { u64 t = v; __asm__("" : "+r"(t)); return v ^ t; }  // 0, but the CPU must wait for v
#define RUN(NAME, AFTER) static double NAME(Table *t, u64 n) { \
  double best = 1e18; \
  for (int rep = 0; rep < 200; rep++) { \
    u64 r = hash(88172645463325252u + rep), last = 0, sum = 0; \
    double t0 = clock_gettime_nsec_np(CLOCK_UPTIME_RAW); \
    for (u64 k = 0; k < 10000; k++) { \
      r ^= r << 13; r ^= r >> 7; r ^= r << 17; \
      u64 v = t->slot[find(t, key_of((u64)(((__uint128_t)r * n) >> 64)), &last, 0)].val; \
      AFTER; \
    } \
    double ns = (clock_gettime_nsec_np(CLOCK_UPTIME_RAW) - t0) / 1e4; \
    if (ns < best) best = ns; \
    if (sum == 42) puts(""); \
  } \
  return best; }
RUN(chained, (r ^= zero(v), sum += v))
RUN(independent, sum += v)
int main(void) {
  pthread_set_qos_class_self_np(QOS_CLASS_USER_INTERACTIVE, 0);
  puts("  table      entries   chained  independent   ns per hit");
  for (int bits = 21; bits <= 25; bits += 4) {
    u64 slots = 1ull << bits, n = (u64)(slots * 0.4768);
    Table t = table_new(slots);
    for (u64 i = 0; i < n; i++) put_new(&t, key_of(i), i);
    double c = chained(&t, n), d = independent(&t, n);
    printf("%4llu MiB %12llu   %7.1f %12.1f   %.1f times\n", slots * 17 >> 20, n, c, d, c / d);
    free(t.ctrl); free(t.slot);
  }
}
