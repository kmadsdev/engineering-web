// The ways through four shapes of a million vertices. Started by rope.py
#include <pthread.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

typedef uint32_t u32;
static u32 n, m, *off, *tgt, *next_, *rope;
static uint8_t *seen;
static u32 *pairs, *pile;
static uint64_t s = 88172645463325252ull;
static u32 rnd(void) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return (u32)(s >> 32); }
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }

static u32 depth, deepest, reached;
static char *first_frame, *low_frame;

static void edge(u32 a, u32 b) { pairs[2 * m] = a; pairs[2 * m + 1] = b; m++; }

static const char *shape(int k) {
    m = 0; n = 1000000;
    if (k == 0) for (u32 i = 0; i + 1 < n; i++) edge(i, i + 1);
    if (k == 1) { n = (1 << 20) - 1; for (u32 i = 0; i < n / 2; i++) { edge(i, 2 * i + 1); edge(i, 2 * i + 2); } }
    if (k == 2) for (u32 i = 0; i < n; i++) {
        u32 x = i % 1000, y = i / 1000;
        if (x < 999) edge(i, i + 1);
        if (y < 999) edge(i, i + 1000);
        if (x > 0) edge(i, i - 1);
        if (y > 0) edge(i, i - 1000);
    }
    if (k == 3) for (u32 i = 0; i < 16 * n; i++) edge(rnd() % n, rnd() % n);
    memset(off, 0, 4 * (size_t)(n + 2));
    for (u32 i = 0; i < m; i++) off[pairs[2 * i] + 2]++;
    for (u32 i = 1; i < n + 2; i++) off[i] += off[i - 1];
    for (u32 i = 0; i < m; i++) tgt[off[pairs[2 * i] + 1]++] = pairs[2 * i + 1];
    return (const char *[]){"chain", "tree", "grid", "random"}[k];
}

__attribute__((noinline)) static void calls(u32 u) {
    seen[u] = 1; reached++;
    if (++depth > deepest) { deepest = depth; low_frame = __builtin_frame_address(0); }
    for (u32 i = off[u]; i < off[u + 1]; i++) if (!seen[tgt[i]]) calls(tgt[i]);
    depth--;
}
static void own_rope(void) {
    u32 k = 1; rope[0] = 0; seen[0] = 1; reached = deepest = 1; next_[0] = off[0];
    while (k) {
        u32 u = rope[k - 1], i = next_[u], end = off[u + 1];
        while (i < end && seen[tgt[i]]) i++;
        next_[u] = i + 1;
        if (i >= end) { k--; continue; }
        u32 v = tgt[i]; seen[v] = 1; reached++; next_[v] = off[v]; rope[k++] = v;
        if (k > deepest) deepest = k;
    }
}
static void push_all(void) {
    u32 k = 1; pile[0] = 0; reached = 0; deepest = 1;
    while (k) {
        u32 u = pile[--k];
        if (seen[u]) continue;
        seen[u] = 1; reached++;
        for (u32 i = off[u]; i < off[u + 1]; i++) if (!seen[tgt[i]]) pile[k++] = tgt[i];
        if (k > deepest) deepest = k;
    }
}
static void queue(void) {
    u32 head = 0, tail = 1; pile[0] = 0; seen[0] = 1; deepest = 1;
    while (head < tail) {
        u32 u = pile[head++];
        for (u32 i = off[u]; i < off[u + 1]; i++) if (!seen[tgt[i]]) { seen[tgt[i]] = 1; pile[tail++] = tgt[i]; }
        if (tail - head > deepest) deepest = tail - head;
    }
    reached = tail;
}
// the control: the same queue, but the next vertex isn't known before everything of this one has arrived
static volatile u32 nothing = 0;
static void queue_waits(void) {
    u32 head = 0, tail = 1, sum = 0, zero = nothing; pile[0] = 0; seen[0] = 1; deepest = 1;
    while (head < tail) {
        u32 u = pile[head++] ^ (sum & zero);
        for (u32 i = off[u]; i < off[u + 1]; i++) {
            u32 v = tgt[i], old = seen[v];
            sum += old;
            if (!old) { seen[v] = 1; pile[tail++] = v; }
        }
    }
    reached = tail;
}
static void *run(void *arg) {
    int timing = *(int *)arg, rounds = timing ? 5 : 1;
    const char *ways[] = {"calls", "own rope", "pile", "queue", "queue that waits"};
    for (int k = 0; k < 4; k++) {
        const char *name = shape(k);
        double best[5] = {1e18, 1e18, 1e18, 1e18, 1e18};
        u32 most[5], got[5]; long frame = 0;
        for (int r = 0; r < rounds; r++) for (int w = 0; w < 4 + timing; w++) {
            memset(seen, 0, n); depth = deepest = reached = 0;
            first_frame = __builtin_frame_address(0);
            double t = now();
            if (w == 0) calls(0);
            if (w == 1) own_rope();
            if (w == 2) push_all();
            if (w == 3) queue();
            if (w == 4) queue_waits();
            t = now() - t;
            if (t < best[w]) best[w] = t;
            most[w] = deepest; got[w] = reached;
            if (w == 0) frame = (first_frame - low_frame) / deepest;
            if (got[w] != got[0]) { printf("the ways differ\n"); exit(1); }
        }
        for (int w = 0; w < 4 + timing; w++) {
            if (timing) printf("%s,%s,%.1f\n", name, ways[w], best[w] / 1e6);
            else printf("%s,%s,%u,%u,%u,%ld\n", name, ways[w], got[w], m, most[w], frame);
        }
    }
    return 0;
}
// the 16 million looks of the random graph in the order of the rows: no walk, nobody waits
static volatile u32 result;
static double sweep(void) {
    double best = 1e18;
    for (int r = 0; r < 5; r++) {
        u32 sum = 0; double t = now();
        for (u32 i = 0; i < m; i++) sum += seen[tgt[i]];
        t = now() - t; result = sum; if (t < best) best = t;
    }
    return best;
}
int main(int argc, char **argv) {
    int timing = argc > 1 && !strcmp(argv[1], "time");
    size_t big = 16000001;
    pairs = malloc(8 * big); tgt = malloc(4 * big); pile = malloc(4 * big);
    off = malloc(4 << 21); next_ = malloc(4 << 21); rope = malloc(4 << 21); seen = malloc(1 << 21);
    pthread_attr_t a; pthread_t t;
    pthread_attr_init(&a); pthread_attr_setstacksize(&a, (size_t)1 << 30);     // room for a million calls
    pthread_create(&t, &a, run, &timing); pthread_join(t, 0);
    if (timing) printf("sweep,,%.1f\n", sweep() / 1e6);
}
