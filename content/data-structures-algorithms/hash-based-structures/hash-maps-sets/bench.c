// Load factor against probes and ns per lookup, in L2 and far outside it. cc -O2 -o bench bench.c && ./bench
#include <stdio.h>
#include <time.h>
#include <pthread.h>
#include "swiss.h"
static u64 key_of(u64 i) { return (i + 1) * 0x9E3779B97F4A7C15u; }   // distinct for every i
static double now(void) { return clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
static inline u64 zero(u64 v) { u64 t = v; __asm__("" : "+r"(t)); return v ^ t; }  // 0, but the CPU must wait for v
// Every lookup starts after the one before it has delivered its result. Best of 200 batches of 10,000, because
// other programs were running: a batch is short enough to fall into a quiet moment.
static double run(Table *t, u64 from, u64 n, int mode) {
  double best = 1e18;
  for (int rep = 0; rep < 200; rep++) {
    u64 r = hash(88172645463325252u + rep), last = 0, N = 10000;
    double t0 = now();
    for (u64 k = 0; k < N; k++) {
      r ^= r << 13; r ^= r >> 7; r ^= r << 17;
      u64 key = key_of(from + (u64)(((__uint128_t)r * n) >> 64));
      if (mode == 0) { r ^= zero(key); continue; }
      int64_t i = find(t, key, &last, 0);
      r ^= i >= 0 ? zero(t->slot[i].val) : zero(last);
    }
    double ns = (now() - t0) / N;
    if (ns < best) best = ns;
    if (r == 42) puts("");
  }
  return best;
}
static void count(Table *t, u64 from, u64 n, double *probes, double *falses) {
  u64 last, N = n < 1000000 ? n : 1000000;
  t->probes = t->falses = 0;
  for (u64 k = 0; k < N; k++) find(t, key_of(from + k * n / N), &last, 1);
  *probes = (double)t->probes / N; *falses = (double)t->falses / N;
}
int main(void) {
  pthread_set_qos_class_self_np(QOS_CLASS_USER_INTERACTIVE, 0);
  int logs[] = { 17, 21, 25 };
  double loads[] = { 0.4375, 0.4768, 0.60, 0.70, 0.80, 0.875 };
  for (int s = 0; s < 3; s++) {
    u64 slots = 1ull << logs[s], n = 0;
    Table t = table_new(slots);
    printf("2^%d slots, %.1f MiB, loop alone %.1f ns\n", logs[s], slots * 17 / 1048576.0, run(&t, 0, slots, 0));
    puts("  load    keys   groups/hit  /miss   false/hit  /miss   tombstones   ns/hit  ns/miss");
    for (int l = 0; l < 6; l++) {
      u64 target = (u64)(loads[l] * slots + 0.5), tomb = 0;
      while (n < target) { put_new(&t, key_of(n), n); n++; }
      double ph, pm, fh, fm;
      count(&t, 0, n, &ph, &fh); count(&t, 1ull << 40, slots, &pm, &fm);
      for (u64 i = 0; i < slots; i++) if (t.ctrl[i] < 0x80) tomb += needs_tombstone(&t, i);
      printf("%.4f %8llu  %8.4f %8.4f  %8.4f %8.4f  %8.4f %%  %7.1f %7.1f\n", (double)n / slots, n, ph, pm, fh, fm,
             100.0 * tomb / n, run(&t, 0, n, 1), run(&t, 1ull << 40, slots, 1));
    }
    free(t.ctrl); free(t.slot);
  }
}
