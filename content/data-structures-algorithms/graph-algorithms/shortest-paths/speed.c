/* All crossings of a street map from its center, four ways to pick the next one. Started by speed.py.
   Map: side x side crossings, seconds per block 10 to 30 on streets, 5 to 7 on every 5th line. */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef uint32_t u32; typedef uint64_t u64;
static u32 n, *off, *to, *cost, *num, *line; static u64 *heap; static size_t top, written;
static u64 seed = 50;
static u32 dice(u32 k) { seed ^= seed << 13; seed ^= seed >> 7; seed ^= seed << 17; return (u32)((seed >> 32) * k >> 32); }
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec + t.tv_nsec / 1e9; }

static void make(u32 side) {
    n = side * side; u32 *right = malloc(4ul * n), *down = malloc(4ul * n);
    for (u32 v = 0; v < n; v++) {
        right[v] = v / side % 5 == 2 ? 5 + dice(3) : 10 + dice(21);
        down[v] = v % side % 5 == 2 ? 5 + dice(3) : 10 + dice(21);
    }
    off = malloc(4ul * (n + 1)); to = malloc(16ul * n); cost = malloc(16ul * n); num = malloc(4ul * n);
    line = malloc(4ul * n); heap = malloc(8ul * 5 * n);
    u32 m = 0;
    for (u32 v = 0; v < n; v++) {
        u32 x = v % side, y = v / side; off[v] = m;
        if (y) to[m] = v - side, cost[m++] = down[v - side];
        if (x) to[m] = v - 1, cost[m++] = right[v - 1];
        if (x + 1 < side) to[m] = v + 1, cost[m++] = right[v];
        if (y + 1 < side) to[m] = v + side, cost[m++] = down[v];
    }
    off[n] = m; free(right); free(down);
}
static void push(u64 s, int d) {                       /* a heap in which each place has d children */
    size_t i = top++; written++;
    while (i && heap[(i - 1) / d] > s) heap[i] = heap[(i - 1) / d], i = (i - 1) / d;
    heap[i] = s;
}
static u64 pop(int d) {
    u64 first = heap[0], s = heap[--top]; size_t i = 0;
    for (;;) {
        size_t c = i * d + 1, best = c, end = c + d < top ? c + d : top;
        if (c >= top) break;
        for (size_t k = c + 1; k < end; k++) if (heap[k] < heap[best]) best = k;
        if (heap[best] >= s) break;
        heap[i] = heap[best]; i = best;
    }
    heap[i] = s; return first;
}
static void with_heap(u32 start, int d) {
    memset(num, 255, 4ul * n); num[start] = 0; top = written = 0; push(start, d);
    while (top) {
        u64 s = pop(d); u32 u = (u32)s, have = (u32)(s >> 32);
        if (have > num[u]) continue;                   /* an old slip */
        for (u32 i = off[u]; i < off[u + 1]; i++)
            if (have + cost[i] < num[to[i]]) num[to[i]] = have + cost[i], push((u64)num[to[i]] << 32 | to[i], d);
    }
}
static void two(u32 s) { with_heap(s, 2); }
static void four(u32 s) { with_heap(s, 4); }
static void buckets(u32 start) {                       /* one pile per number, 32 piles used in a ring */
    static u32 *pile[32]; static size_t have[32], room[32];
    memset(num, 255, 4ul * n); memset(have, 0, sizeof have); num[start] = 0;
    if (!room[0]) for (int b = 0; b < 32; b++) pile[b] = malloc(4 * (room[b] = 1024));
    pile[0][have[0]++] = start;
    for (u32 at = 0, empty = 0; empty < 32; at++) {
        u32 b = at % 32; empty = have[b] ? 0 : empty + 1;
        while (have[b]) {
            u32 u = pile[b][--have[b]];
            if (num[u] != at) continue;
            for (u32 i = off[u]; i < off[u + 1]; i++) if (at + cost[i] < num[to[i]]) {
                u32 v = to[i], c = (at + cost[i]) % 32; num[v] = at + cost[i];
                if (have[c] == room[c]) pile[c] = realloc(pile[c], 4 * (room[c] *= 2));
                pile[c][have[c]++] = v;
            }
        }
    }
}
static void queue(u32 start) {                         /* breadth-first: every road counts as one step */
    memset(num, 255, 4ul * n); num[start] = 0; line[0] = start;
    for (u32 head = 0, end = 1; head < end; head++) {
        u32 u = line[head];
        for (u32 i = off[u]; i < off[u + 1]; i++) if (num[to[i]] == ~0u) num[to[i]] = num[u] + 1, line[end++] = to[i];
    }
}
int main(void) {
    struct { const char *name; void (*run)(u32); } way[] = {{"queue, all roads equal", queue}, {"32 buckets", buckets}, {"heap, 4 children", four}, {"heap, 2 children", two}};
    u32 sides[] = {100, 316, 1000, 2000};
    for (int s = 0; s < 4; s++) {
        make(sides[s]); double best[4] = {9, 9, 9, 9}; u64 sum[4] = {0};
        for (int round = 0; round < (s < 2 ? 25 : s < 3 ? 7 : 3); round++) for (int w = 0; w < 4; w++) {
            double t = now(); way[w].run(n / 2 + sides[s] / 2); t = now() - t; if (t < best[w]) best[w] = t;
            sum[w] = 0; for (u32 v = 0; v < n; v++) sum[w] += num[v];
        }
        if (sum[1] != sum[2] || sum[2] != sum[3]) return puts("different answers"), 1;
        printf("%u crossings, %u road entries, %.2f slips per crossing\n", n, off[n], (double)written / n);
        for (int w = 0; w < 4; w++) printf("  %-24s%9.1f ms %7.1f ns per crossing\n", way[w].name, best[w] * 1e3, best[w] * 1e9 / n);
        free(off); free(to); free(cost); free(num); free(line); free(heap);
    }
}
