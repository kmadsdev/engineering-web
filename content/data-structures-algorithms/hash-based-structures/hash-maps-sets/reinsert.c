// Copy a table into a new one in slot order: what Rust's HashMap did until 2016. cc -O2 -o reinsert reinsert.c && ./reinsert
// Linear probing, powers of two, growth at 90 %. A "look" is one slot that an insert or a growth step examines.
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
typedef uint64_t u64;
typedef struct { u64 *key, slots, n, seed, looks; } Table;          // key 0 = empty
static u64 hash(u64 x, u64 seed) { x ^= seed; x ^= x >> 33; x *= 0xff51afd7ed558ccdu; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53u; return x ^ x >> 33; }
static void place(Table *t, u64 key) {
  u64 at = hash(key, t->seed) & (t->slots - 1);
  while (t->looks++, t->key[at]) at = (at + 1) & (t->slots - 1);
  t->key[at] = key; t->n++;
}
static void put(Table *t, u64 key) {
  if ((t->n + 1) * 10 > t->slots * 9) {
    Table big = { calloc(t->slots * 2, 8), t->slots * 2, 0, t->seed, t->looks };
    for (u64 i = 0; i < t->slots; i++) if (t->key[i]) place(&big, t->key[i]);
    free(t->key); *t = big;
  }
  place(t, key);
}
static Table empty(u64 seed) { return (Table){ calloc(16, 8), 16, 0, seed, 0 }; }
int main(void) {
  puts("entries,fresh,same_seed,other_seed");
  for (u64 n = 2458; n <= 157286; n *= 2) {                          // 60 % of a power of two
    Table a = empty(1), same = empty(1), other = empty(2);
    for (u64 k = 1; k <= n; k++) put(&a, k);
    for (u64 i = 0; i < a.slots; i++) if (a.key[i]) { put(&same, a.key[i]); put(&other, a.key[i]); }
    printf("%llu,%.1f,%.1f,%.1f\n", n, (double)a.looks / n, (double)same.looks / n, (double)other.looks / n);
    free(a.key); free(same.key); free(other.key);
  }
}
