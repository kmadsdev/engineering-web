// One merge of 2 x 50,000 records of 16 bytes. Build and run: python3 native.py guess.c
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
typedef struct { int64_t time, number; } Photo;
enum { N = 50000 };
static Photo a[N], b[N], out[2 * N];
static volatile int64_t sink;

// The two notes keep the compiler from joining the branches. Without them it removes the jump by itself.
__attribute__((noinline)) static void with_jump(void) {
    int i = 0, j = 0, k = 0;
    while (i < N && j < N) {
        if (a[i].time <= b[j].time) { __asm__ volatile("// left");  out[k++] = a[i++]; }
        else                        { __asm__ volatile("// right"); out[k++] = b[j++]; }
    }
    memcpy(out + k, a + i, (N - i) * sizeof(Photo));
    memcpy(out + k + N - i, b + j, (N - j) * sizeof(Photo));
}
__attribute__((noinline)) static void without_jump(void) {
    int i = 0, j = 0, k = 0;
    while (i < N && j < N) {
        int right = b[j].time < a[i].time;
        const Photo *from = __builtin_unpredictable(right) ? &b[j] : &a[i];
        out[k++] = *from;
        j += right;
        i += 1 - right;
    }
    memcpy(out + k, a + i, (N - i) * sizeof(Photo));
    memcpy(out + k + N - i, b + j, (N - j) * sizeof(Photo));
}
// N steps from the front and N from the back. Two equal piles never run out of photos before that.
__attribute__((noinline)) static void both_ends(void) {
    const Photo *i = a, *j = b, *x = a + N - 1, *y = b + N - 1;
    for (int k = 0; k < N; k++) {
        int right = j->time < i->time;
        out[k] = *(__builtin_unpredictable(right) ? j : i);
        j += right;
        i += 1 - right;
        int left = y->time < x->time;               // on the same day the right one is the later one
        out[2 * N - 1 - k] = *(__builtin_unpredictable(left) ? x : y);
        x -= left;
        y -= 1 - left;
    }
}
static double run(void (*merge)(void)) {
    struct timespec s, e;
    clock_gettime(CLOCK_MONOTONIC, &s);
    merge();
    clock_gettime(CLOCK_MONOTONIC, &e);
    for (int k = 1; k < 2 * N; k++)
        if (out[k - 1].time > out[k].time || (out[k - 1].time == out[k].time && out[k - 1].number > out[k].number)) abort();
    sink += out[N].number;
    return ((e.tv_sec - s.tv_sec) * 1e9 + (e.tv_nsec - s.tv_nsec)) / (2 * N);
}
static uint64_t state = 35;
static uint64_t dice(void) { state ^= state << 13; state ^= state >> 7; state ^= state << 17; return state; }
static int fill(int stretch) {               // 0: every photo from a random pile. Otherwise both piles take turns with whole stretches
    int i = 0, j = 0, changes = 0, last = 0;
    for (int64_t t = 0; i < N || j < N; t++) {
        int right = stretch ? (t / stretch) % 2 : (int)(dice() >> 40 & 1);
        if (right ? j == N : i == N) { if (stretch) continue; right = !right; }
        if (right) b[j] = (Photo){t, N + j}, j++; else a[i] = (Photo){t, i}, i++;
        changes += right != last;
        last = right;
    }
    return changes;
}
int main(void) {
    int stretches[] = {0, 1, 100}, changes = 0;
    double best[3][3];
    for (int c = 0; c < 3; c++) best[c][0] = best[c][1] = best[c][2] = 1e9;
    for (int round = 0; round < 400; round++)
        for (int c = 0; c < 3; c++) {
            int n = fill(stretches[c]);
            if (c == 0) changes = n;
            double x = run(with_jump), y = run(without_jump);
            if (x < best[c][0]) best[c][0] = x;
            if (y < best[c][1]) best[c][1] = y;
            double z = run(both_ends);
            if (z < best[c][2]) best[c][2] = z;
        }
    const char *name[] = {"random pile each time", "left, right, left, right", "100 left, 100 right"};
    printf("ns per photo, fastest of 400      with a jump   without   both ends\n");
    for (int c = 0; c < 3; c++) printf("%-30s %14.2f %9.2f %11.2f\n", name[c], best[c][0], best[c][1], best[c][2]);
    printf("in the random row the pile changed after %.1f %% of the photos\n", 100.0 * changes / (2 * N));
    printf("one wrong guess costs about (%.2f - %.2f) / 0.5 = %.1f ns\n", best[0][0], best[2][0], (best[0][0] - best[2][0]) / 0.5);
}
