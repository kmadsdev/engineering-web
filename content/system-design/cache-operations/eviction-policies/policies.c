// Ten eviction policies on the same reads: Mare's cache at 1/400. 100,000 fragments, 250 reads/s, Zipf 0.8.
// Build: cc -O2 -o policies policies.c -lm     Run: ./policies hits, export, shift or sample
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <assert.h>
#define N 100000                 // fragments
#define X 12500                  // keys of the export, each read once
#define R 3000000                // reads = 12,000 s of the model
#define K (N + X)
#define S 5000                   // the most popular fragments get half of all reads: 5 x 5000^0.2 - 4.44 = 23.0 of 45.6
typedef unsigned long long u64;
enum { BELADY, LFU_ALL, LFU, S3FIFO, SIEVE, REDIS_LFU, CLOCK, LRU, REDIS_LRU, FIFO, POLICIES };
// "LFU all" also remembers how often keys were read that have left. "LFU" forgets them
static const char *name[] = {"Belady", "LFU all", "LFU", "S3-FIFO", "SIEVE", "Redis LFU", "CLOCK", "LRU", "Redis LRU", "FIFO"};
static int *trace, len, decay = 1;             // minutes, Redis's lfu-decay-time
static int *nextuse;
static u64 s = 88172645463325252ULL;
static u64 rnd(void) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; }
static double uni(void) { return (rnd() >> 11) / 9007199254740992.0; }

static void make(int export_at, int shift_at) { // 0: never. An export adds one read after every 20 others. A shift gives S popular keys new names
    static double cdf[N]; double sum = 0;
    for (int i = 0; i < N; i++) cdf[i] = sum += pow(i + 1, -0.8);
    trace = malloc((R + X) * sizeof(int)); len = 0; s = 88172645463325252ULL;
    for (int r = 0, x = 0; r < R; r++) {
        double u = uni() * sum; int lo = 0, hi = N - 1;
        while (lo < hi) { int m = (lo + hi) / 2; if (cdf[m] < u) lo = m + 1; else hi = m; }
        if (shift_at && r >= shift_at) lo = lo < S ? lo + N / 2 : lo >= N / 2 && lo < N / 2 + S ? lo - N / 2 : lo;
        trace[len++] = lo;
        if (export_at && r >= export_at && x < X && r % 20 == 0) trace[len++] = N + x++;
    }
    nextuse = malloc(len * sizeof(int)); int *last = malloc(K * sizeof(int));
    for (int k = 0; k < K; k++) last[k] = 0x7fffffff;
    for (int i = len - 1; i >= 0; i--) { nextuse[i] = last[trace[i]]; last[trace[i]] = i; }
    free(last);
}
// a list over key numbers: head = newest, tail = oldest. Index K is the ring's end. Two lists for S3-FIFO
static int prv[2][K + 1], nxt[2][K + 1], size[2];
static void unlink_(int l, int k) { nxt[l][prv[l][k]] = nxt[l][k]; prv[l][nxt[l][k]] = prv[l][k]; size[l]--; }
static void front(int l, int k) { int h = nxt[l][K]; nxt[l][k] = h; prv[l][k] = K; prv[l][h] = k; nxt[l][K] = k; size[l]++; }
// a heap over key numbers: the smallest rank leaves first
static u64 rank_[K]; static int heap[K + 1], pos[K], hn;
static void put(int i, int k) { heap[i] = k; pos[k] = i; }
static void fix(int i) {
    int k = heap[i];
    while (i > 1 && rank_[heap[i / 2]] > rank_[k]) { put(i, heap[i / 2]); i /= 2; }
    for (int c; (c = 2 * i) <= hn; i = c) {
        if (c < hn && rank_[heap[c + 1]] < rank_[heap[c]]) c++;
        if (rank_[heap[c]] >= rank_[k]) break;
        put(i, heap[c]);
    }
    put(i, k);
}
static int pop(void) { int k = heap[1]; put(1, heap[hn--]); if (hn) fix(1); return k; }

static char in[K]; static unsigned char bit[K]; static int count[K], clk[K], slot[K], key[K], used, ghost_at[K];
static double idle(int p, int k, int now) {    // what Redis compares: the larger, the sooner it goes
    if (p == REDIS_LRU) return now / 250 - clk[k] / 250;                     // its clock ticks in seconds
    int gone = (now / 15000 - clk[k] / 15000) / decay;                       // and in minutes for LFU
    return 255 - (gone > count[k] ? 0 : count[k] - gone);
}
static int pool[16], pooln;
static int redis_victim(int p, int now) {      // 5 samples go into a pool of 16, the best of the pool leaves
    for (;;) {
        for (int j = 0; j < 5; j++) {
            int k = key[rnd() % used], i, dup = 0;
            for (i = 0; i < pooln; i++) dup |= pool[i] == k;
            if (dup) continue;
            if (pooln < 16) { pool[pooln++] = k; continue; }
            int w = 0; for (i = 1; i < 16; i++) if (idle(p, pool[i], now) < idle(p, pool[w], now)) w = i;
            if (idle(p, k, now) > idle(p, pool[w], now)) pool[w] = k;
        }
        while (pooln) {
            int b = 0; for (int i = 1; i < pooln; i++) if (idle(p, pool[i], now) > idle(p, pool[b], now)) b = i;
            int k = pool[b]; pool[b] = pool[--pooln];
            if (in[k]) return k;
        }
    }
}
static int moved_at = -1; static double jump;  // misses/s at the moment of the shift, from what is in the cache at that moment
static double at_once(void) {
    double all = 0, lost = 0;
    for (int i = 0; i < N; i++) {
        double w = pow(i + 1, -0.8); all += w;
        if (!in[i < S ? i + N / 2 : i >= N / 2 && i < N / 2 + S ? i - N / 2 : i]) lost += w;
    }
    return 100000 * lost / all;
}
// returns hits of the shop's own reads after `from`; win[] gets them per 50,000 reads (200 s)
static double sim(int p, int cap, int from, int *win) {
    memset(in, 0, sizeof in); memset(bit, 0, sizeof bit); memset(count, 0, sizeof count); memset(ghost_at, 0, sizeof ghost_at);
    for (int l = 0; l < 2; l++) { prv[l][K] = nxt[l][K] = K; size[l] = 0; }
    hn = used = pooln = 0; int hand = K, small = cap / 10, entered = 0; s = 1234567;
    long hits = 0, own = 0;
    for (int t = 0; t < len; t++) {
        int k = trace[t], hit = in[k];
        if (k < N) { if (own == moved_at) jump = at_once(); if (own >= from) hits += hit; if (win) win[own / 50000] += hit; own++; }
        if (p == LFU || p == LFU_ALL) { count[k]++; rank_[k] = (u64)count[k] << 32 | (unsigned)t; if (hit) fix(pos[k]); }
        if (p == BELADY) { rank_[k] = 0x80000000ULL - nextuse[t]; if (hit) fix(pos[k]); }
        if (p == REDIS_LFU && hit) {
            count[k] = 255 - (int)idle(p, k, t);
            int b = count[k] > 5 ? count[k] - 5 : 0;
            if (count[k] < 255 && uni() < 1.0 / (b * 10 + 1)) count[k]++;
        }
        if (p == REDIS_LFU || p == REDIS_LRU) clk[k] = t;
        if (hit) {
            if (p == LRU) { unlink_(0, k); front(0, k); }
            else if (p == S3FIFO) { if (bit[k] < 3) bit[k]++; }
            else bit[k] = 1;
            continue;
        }
        in[k] = 1; used++;                     // a miss: someone may have to go, then the newcomer enters
        int v = -1;
        if (used > cap) switch (p) {
            case LFU: case LFU_ALL: case BELADY: v = pop(); if (p == LFU) count[v] = 0; break;
            case LRU: case FIFO: v = prv[0][K]; unlink_(0, v); break;
            case CLOCK:
                while (bit[v = prv[0][K]]) { bit[v] = 0; unlink_(0, v); front(0, v); }
                unlink_(0, v); break;
            case SIEVE:
                if (hand == K) hand = prv[0][K];
                while (bit[hand]) { bit[hand] = 0; hand = prv[0][hand]; if (hand == K) hand = prv[0][K]; }
                v = hand; hand = prv[0][v]; unlink_(0, v); break;
            case REDIS_LRU: case REDIS_LFU: used--; v = redis_victim(p, t); used++; break;
            case S3FIFO:
                while (v < 0) {
                    if (size[0] >= small) {    // list 0 = small, list 1 = main
                        int c = prv[0][K]; unlink_(0, c);
                        if (bit[c] > 1) { bit[c] = 0; front(1, c); } else { v = c; ghost_at[c] = ++entered; }
                    } else {
                        int c = prv[1][K]; unlink_(1, c);
                        if (bit[c]) { bit[c]--; front(1, c); } else v = c;
                    }
                }
        }
        if (v >= 0) { in[v] = 0; used--; }
        if (p == LFU || p == LFU_ALL || p == BELADY) { put(++hn, k); fix(hn); }
        else if (p == S3FIFO) { front(ghost_at[k] && entered - ghost_at[k] < cap - small, k); ghost_at[k] = 0; bit[k] = 0; }
        else if (p == REDIS_LFU || p == REDIS_LRU) { slot[k] = v >= 0 ? slot[v] : used - 1; key[slot[k]] = k; count[k] = 5; }
        else { bit[k] = 0; front(0, k); }
    }
    return 100.0 * hits / (own - from);
}
int main(int argc, char **argv) {
    int shift = argc > 1 && !strcmp(argv[1], "shift");
    if (shift || (argc > 1 && !strcmp(argv[1], "export"))) {
        int cap = 80000, start = 2000000; make(shift ? 0 : start, shift ? start : 0);   // 96 GB of 120
        printf("misses/s of the shop's own reads, memory 96 GB. %s\n%-7s", shift ? "At minute 0 half of all reads move to other fragments" : "The export runs from minute 0 to 17", "minute");
        int order[] = {LFU_ALL, LFU, S3FIFO, SIEVE, CLOCK, LRU, FIFO, REDIS_LFU, REDIS_LFU}, win[9][90] = {{0}}; double first[9]; moved_at = shift ? start : -1;
        for (int j = 0; j < 9; j++) { decay = j == 8 ? 60 : 1; sim(order[j], cap, 0, win[j]); first[j] = jump; printf("%10s", j == 8 ? "decay 60" : name[order[j]]); }
        for (int w = 38; w < 60; w++) {
            printf("\n%4.0f   ", (w + 1 - 40) * 200 / 60.0);
            for (int j = 0; j < 9; j++) printf("%10d", 2 * (50000 - win[j][w]));   // 100,000/s x share of misses
        }
        if (shift) { printf("\nat once "); for (int j = 0; j < 9; j++) printf(j ? "%10.0f" : "%9.0f", first[j]); }
        puts(""); return 0;
    }
    make(0, 0);
    if (argc > 1 && !strcmp(argv[1], "sample")) {        // keep every tenth KEY with all its reads, and a tenth of the places
        double full[4], part[4]; int p[] = {LFU, S3FIFO, LRU, FIFO}, own = 0;
        for (int j = 0; j < 4; j++) full[j] = sim(p[j], 60000, 2000000, 0);
        for (int i = 0; i < len; i++) if ((unsigned)trace[i] * 2654435761u >> 16 < 6554) trace[own++] = trace[i];
        len = own;
        printf("hit ratio at 72 GB   all %d reads   every tenth key, %d reads   the same, misses / expected reads\n", R, len);
        for (int j = 0; j < 4; j++) {                    // the last third should be 100,000 reads, whatever keys the dice took
            part[j] = sim(p[j], 6000, len - len / 3, 0);
            printf("%-20s%18.1f%28.1f%38.1f\n", name[p[j]], full[j], part[j], 100 - (100 - part[j]) * (len / 3) / 100000);
        }
        return 0;
    }
    printf("hit ratio in %%, start empty, reads 2,000,001 to 3,000,000\n%6s%5s", "memory", "");
    for (int p = 0; p < POLICIES; p++) printf("%10s", name[p]);
    double prev[POLICIES + 1] = {0}, need[POLICIES + 1] = {0}; int before = 0;
    int caps[] = {5000, 10000, 20000, 40000, 60000, 66667, 70000, 80000, 90000};
    for (int c = 0; c < 9; c++) {
        printf("\n%4.0f GB %3.0f%%", caps[c] * 1.2e-3, caps[c] / 1000.0);
        for (int p = 0; p <= POLICIES; p++) {
            if (p == POLICIES) { decay = 60; }
            double h = p < POLICIES ? sim(p, caps[c], 2000000, 0) : sim(REDIS_LFU, caps[c], 2000000, 0);
            decay = 1; printf(p < POLICIES ? "%10.1f" : "   (decay 60: %.1f)", h);
            if (h >= 88 && prev[p] < 88) need[p] = before + (caps[c] - before) * (88 - prev[p]) / (h - prev[p]);
            prev[p] = h;
        }
        before = caps[c];
    }
    printf("\nGB for 88%% ");
    for (int p = 0; p < POLICIES; p++) printf("%10.0f", need[p] * 1.2e-3);
    printf("   (decay 60: %.0f)", need[POLICIES] * 1.2e-3);
    double all = 0, top = 0;                   // by hand: always keep the 50,000 most popular
    for (int i = 0; i < N; i++) { all += pow(i + 1, -0.8); if (i < 50000) top = all; }
    double hand = (5 * pow(50000, 0.2) - 4.44) / (5 * pow(100000, 0.2) - 4.44);
    assert(fabs(top / all - hand) < 0.001);
    double lo = 0, hi = 1e6, places = 0, found = 0;      // LRU by formula (Che): the time T after which an unread entry leaves
    for (int step = 0; step < 60; step++) {
        double T = (lo + hi) / 2; places = found = 0;
        for (int i = 0; i < N; i++) { double q = pow(i + 1, -0.8) / all, in_ = 1 - exp(-q * 250 * T); places += in_; found += q * in_; }
        if (places < 80000) lo = T; else hi = T;
    }
    printf("\nthe 50,000 most popular carry %.1f %% of all reads\n", 100 * hand);
    printf("LRU at 96 GB by formula: %.1f %%, and an entry that nobody reads again leaves after %.0f minutes\n", 100 * found, lo / 60);
}
