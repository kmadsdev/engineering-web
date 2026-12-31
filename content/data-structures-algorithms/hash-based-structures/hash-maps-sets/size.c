// Time per lookup against the size of the table, at 70 % load. cc -O2 -o size size.c && ./size
#include <stdio.h>
#include <time.h>
#include <pthread.h>
#include "swiss.h"
static u64 key_of(u64 i) { return (i + 1) * 0x9E3779B97F4A7C15u; }
static inline u64 zero(u64 v) { u64 t = v; __asm__("" : "+r"(t)); return v ^ t; }  // 0, but the CPU must wait for v
static double run(Table *t, u64 from, u64 n) {           // every lookup waits for the one before it
  double best = 1e18;
  for (int rep = 0; rep < 100; rep++) {
    u64 r = hash(88172645463325252u + rep), last = 0;
    double t0 = clock_gettime_nsec_np(CLOCK_UPTIME_RAW);
    for (u64 k = 0; k < 10000; k++) {
      r ^= r << 13; r ^= r >> 7; r ^= r << 17;
      int64_t i = find(t, key_of(from + (u64)(((__uint128_t)r * n) >> 64)), &last, 0);
      r ^= i >= 0 ? zero(t->slot[i].val) : zero(last);
    }
    double ns = (clock_gettime_nsec_np(CLOCK_UPTIME_RAW) - t0) / 1e4;
    if (ns < best) best = ns;
    if (r == 42) puts("");
  }
  return best;
}
int main(void) {
  pthread_set_qos_class_self_np(QOS_CLASS_USER_INTERACTIVE, 0);
  puts("slots,entries,kib,hit,miss");
  for (int bits = 6; bits <= 26; bits++) {
    u64 slots = 1ull << bits, n = slots * 7 / 10;
    Table t = table_new(slots);
    for (u64 i = 0; i < n; i++) put_new(&t, key_of(i), i);
    double hit = run(&t, 0, n), miss = run(&t, 1ull << 40, slots);
    printf("2^%d,%llu,%.1f,%.1f,%.1f\n", bits, n, slots * 17 / 1024.0, hit, miss);
    free(t.ctrl); free(t.slot);
  }
}
