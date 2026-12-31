// One session id in the reference table: look up, delete, look up again. cc -O2 -o group group.c && ./group
#include <stdio.h>
#include "swiss.h"
static u64 key_of(u64 i) { return (i + 1) * 0x9E3779B97F4A7C15u; }
static void row(const char *name, Table *t, u64 at) {
  printf("%-22s", name);
  for (u64 k = 0; k < W; k++) printf(" %02x", t->ctrl[(at + k) & t->mask]);
  puts("");
}
static unsigned bits(Table *t, u64 at, uint8_t b) {      // the 16-bit mask that pmovmskb would give
  unsigned m = 0;
  for (u64 k = 0; k < W; k++) m |= (unsigned)(t->ctrl[(at + k) & t->mask] == b) << k;
  return m;
}
static void show(Table *t, u64 key) {
  u64 h = hash(key), pos = h & t->mask, last;
  uint8_t tag = h >> 57;
  printf("key %016llx  hash %016llx  tag %02x  start slot %llu\n", key, h, tag, pos);
  row("  control bytes", t, pos);
  unsigned m = bits(t, pos, tag);
  printf("  tag mask 0x%04x, empty mask 0x%04x\n", m, bits(t, pos, EMPTY));
  for (; m; m &= m - 1) {
    u64 i = (pos + __builtin_ctz(m)) & t->mask;
    printf("  candidate %d: slot %llu holds %016llx -> %s\n", __builtin_ctz(m), i, t->slot[i].key,
           t->slot[i].key == key ? "equal, found" : "other key, go on");
    if (t->slot[i].key == key) break;
  }
  printf("  find() = %lld\n", (long long)find(t, key, &last, 0));
}
static void raw(Table *t, u64 i) {                       // the 16 bytes of a slot as they lie in memory
  const uint8_t *b = (const uint8_t *)&t->slot[i];
  printf("  slot %llu, control byte %02x, bytes", i, t->ctrl[i]);
  for (int k = 0; k < 16; k++) printf("%s%02x", k == 8 ? " | " : " ", b[k]);
  printf("  value %llu\n", t->slot[i].val);
}
static void drop(Table *t, u64 key) {
  u64 last, i = (u64)find(t, key, &last, 0);
  row("  16 before the slot", t, i - W);
  row("  16 from the slot", t, i);
  u64 b = high(match(t->ctrl + ((i - W) & t->mask), EMPTY)), a = low(match(t->ctrl + i, EMPTY));
  erase(t, i);
  printf("  full run %llu before + %llu after = %llu -> write %02x\n", b, a, a + b, t->ctrl[i]);
}
int main(void) {
  Table t = table_new(1ull << 21);
  u64 n = 1000000, last, pick = n, rare = n, tomb = 0;
  for (u64 i = 0; i < n; i++) put_new(&t, key_of(i), i);
  for (u64 i = 0; i < n; i++) {
    t.falses = t.probes = 0;
    u64 s = (u64)find(&t, key_of(i), &last, 1), need = (u64)needs_tombstone(&t, s);
    tomb += need;
    if (pick == n && t.falses == 1 && t.probes == 1) pick = i;
    if (rare == n && need) rare = i;
  }
  printf("%llu entries in 2^21 slots, load %.3f, %llu of them would leave a tombstone\n\n", n, n / 2097152.0, tomb);
  puts("1. LOOK UP");  show(&t, key_of(pick));
  u64 at = hash(key_of(pick)) & t.mask;
  for (u64 k = 0; k < 4; k++) raw(&t, at + k);
  puts("2. DELETE");   drop(&t, key_of(pick));
  puts("3. LOOK UP");  show(&t, key_of(pick));
  if (rare < n) { puts("4. DELETE A KEY IN A FULL RUN"); drop(&t, key_of(rare)); }
}
