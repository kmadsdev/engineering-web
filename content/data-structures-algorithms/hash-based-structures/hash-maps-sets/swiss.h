// A small Swiss table: 8-byte keys and values, 16 control bytes per group, fixed size, no growth.
// Encoding and delete rule of Rust's hashbrown: full 0xxxxxxx, EMPTY 11111111, DELETED 10000000.
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t u64;
typedef struct { u64 key, val; } Slot;
typedef struct { uint8_t *ctrl; Slot *slot; u64 mask, items, probes, falses; } Table;
enum { EMPTY = 0xFF, DELETED = 0x80, W = 16 };
#ifdef __SSE2__                                   // x86-64: 1 bit per slot
#include <emmintrin.h>
#define S 0
static inline u64 match(const uint8_t *g, uint8_t b) {
  return _mm_movemask_epi8(_mm_cmpeq_epi8(_mm_loadu_si128((const __m128i *)g), _mm_set1_epi8((char)b)));
}
#else                                             // arm64: 1 bit in every 4, NEON has no pmovmskb
#include <arm_neon.h>
#define S 2
static inline u64 match(const uint8_t *g, uint8_t b) {
  uint8x16_t eq = vceqq_u8(vld1q_u8(g), vdupq_n_u8(b));
  return vget_lane_u64(vreinterpret_u64_u8(vshrn_n_u16(vreinterpretq_u16_u8(eq), 4)), 0) & 0x8888888888888888u;
}
#endif
static inline u64 low(u64 m) { return m ? (u64)__builtin_ctzll(m) >> S : W; }        // first slot that is set
static inline u64 high(u64 m) { return m ? (u64)(__builtin_clzll(m) - (S ? 0 : 48)) >> S : W; }
static inline u64 hash(u64 x) {                   // the finalizer of MurmurHash3
  x ^= x >> 33; x *= 0xff51afd7ed558ccdu; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53u; return x ^ x >> 33;
}
static Table table_new(u64 slots) {
  Table t = { malloc(slots + W), NULL, slots - 1, 0, 0, 0 };
  if (posix_memalign((void **)&t.slot, 128, slots * sizeof(Slot))) abort();
  memset(t.ctrl, EMPTY, slots + W);
  memset(t.slot, 0, slots * sizeof(Slot));
  return t;
}
static inline void set_ctrl(Table *t, u64 i, uint8_t c) {   // the first group is mirrored behind the last slot
  t->ctrl[i] = c;
  t->ctrl[((i - W) & t->mask) + W] = c;
}
// Returns the slot, or -1. *last gets the final mask, so that a caller can chain on it. COUNT adds statistics.
static inline int64_t find(Table *t, u64 key, u64 *last, int COUNT) {
  u64 h = hash(key), pos = h & t->mask, step = 0;
  for (;;) {
    if (COUNT) t->probes++;
    for (u64 m = match(t->ctrl + pos, h >> 57); m; m &= m - 1) {
      u64 i = (pos + low(m)) & t->mask;
      if (t->slot[i].key == key) return (int64_t)i;
      if (COUNT) t->falses++;
    }
    if ((*last = match(t->ctrl + pos, EMPTY))) return -1;
    pos = (pos + (step += W)) & t->mask;
  }
}
static void put_new(Table *t, u64 key, u64 val) {  // the key must not be in the table
  u64 h = hash(key), pos = h & t->mask, step = 0, m;
  while (!(m = match(t->ctrl + pos, EMPTY) | match(t->ctrl + pos, DELETED))) pos = (pos + (step += W)) & t->mask;
  u64 i = (pos + low(m)) & t->mask;
  set_ctrl(t, i, h >> 57);
  t->slot[i] = (Slot){ key, val };
  t->items++;
}
static int needs_tombstone(Table *t, u64 i) {      // could a probe have seen 16 slots without an empty one here?
  u64 before = high(match(t->ctrl + ((i - W) & t->mask), EMPTY)), after = low(match(t->ctrl + i, EMPTY));
  return before + after >= W;
}
static inline void erase(Table *t, u64 i) { set_ctrl(t, i, needs_tombstone(t, i) ? DELETED : EMPTY); t->items--; }
