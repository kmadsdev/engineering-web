// One in-order walk, the same tree, its nodes laid out in memory in four ways, and three ways to come back. cc -O2 bench.c -o bench && ./bench
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
struct node { int64_t key; struct node *left, *right; };
static int32_t *place; static struct node *pool, *pools[4]; static int64_t sum;
static int next_place;
static double now(void) { struct timespec t; clock_gettime(CLOCK_UPTIME_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
// nodes have heap numbers 1..n (children 2i, 2i + 1). place[i] = where node i lies
static void before(int i, int n) { if (i > n) return; place[i] = next_place++; before(2 * i, n); before(2 * i + 1, n); }
static void between(int i, int n) { if (i > n) return; between(2 * i, n); place[i] = next_place++; between(2 * i + 1, n); }
static void link_up(int n) {
    for (int i = 1; i <= n; i++) {
        struct node *p = &pool[place[i]];
        p->key = i; p->left = 2 * i <= n ? &pool[place[2 * i]] : NULL; p->right = 2 * i + 1 <= n ? &pool[place[2 * i + 1]] : NULL;
    }
}
static void lay(int kind, int n) {
    next_place = 0;
    if (kind == 0) before(1, n);
    else if (kind == 1) between(1, n);
    else for (int i = 1; i <= n; i++) place[i] = i - 1;            // level by level
    if (kind == 3) for (int i = n; i > 1; i--) { int j = 1 + (int)(((uint64_t)arc4random() << 32 | arc4random()) % (uint64_t)i), t = place[i]; place[i] = place[j]; place[j] = t; }
    link_up(n);
}
static void calls(struct node *p) { if (!p) return; calls(p->left); sum = sum * 31 + p->key; calls(p->right); }
static void rope(struct node *p) {
    struct node *stack[64]; int top = 0;
    while (p || top) { while (p) { stack[top++] = p; p = p->left; } p = stack[--top]; sum = sum * 31 + p->key; p = p->right; }
}
static void threads(struct node *p) {
    while (p) {
        if (!p->left) { sum = sum * 31 + p->key; p = p->right; continue; }
        struct node *last = p->left;
        while (last->right && last->right != p) last = last->right;
        if (!last->right) { last->right = p; p = p->left; } else { last->right = NULL; sum = sum * 31 + p->key; p = p->right; }
    }
}
// the fastest of many rounds, in which the variants take turns: a slow moment of the computer hits all of them
static double once(void (*walk)(struct node *), struct node *root, int64_t *answer) {
    sum = 0; double t = now(); walk(root); t = now() - t; *answer = sum; return t;
}
static void down(struct node *p) { while (p) { sum = sum * 31 + p->key; p = p->left; } }
static void corridor(int shuffled, int n) {                         // every node has only a left child: each address stands in the node before
    for (int i = 0; i < n; i++) place[i] = i;
    if (shuffled) for (int i = n - 1; i > 0; i--) { int j = (int)(arc4random_uniform((uint32_t)i + 1)), t = place[i]; place[i] = place[j]; place[j] = t; }
    for (int i = 0; i < n; i++) { struct node *p = &pool[place[i]]; p->key = i; p->right = NULL; p->left = i + 1 < n ? &pool[place[i + 1]] : NULL; }
}
int main(void) {
    int most = (1 << 22) - 1;
    place = malloc(sizeof(int32_t) * (most + 1L)); int64_t answer, want;
    for (int k = 0; k < 4; k++) pools[k] = malloc(sizeof(struct node) * (long)most);
    puts("   nodes      size      pre-order   in-order  by levels  shuffled   ns per node, calls, fastest round");
    for (int h = 10; h <= 22; h += 2) {
        int n = (1 << h) - 1; struct node *root[4]; double t[4] = {1e18, 1e18, 1e18, 1e18};
        for (int k = 0; k < 4; k++) { pool = pools[k]; lay(k, n); root[k] = &pool[place[1]]; }
        once(calls, root[0], &want);
        for (int r = 0; r < (n < 100000 ? 400 : 16); r++) for (int k = 0; k < 4; k++) {
            double x = once(calls, root[k], &answer); if (x < t[k]) t[k] = x;
            if (answer != want) { puts("different answers"); return 1; }
        }
        printf("%8d %7.2f MiB %10.1f %12.1f %10.1f %9.1f\n", n, n * 24.0 / 1048576, t[0] / n, t[1] / n, t[2] / n, t[3] / n);
    }
    int n = (1 << 20) - 1; const char *name[] = {"calls", "own rope", "threads"}; void (*walks[])(struct node *) = {calls, rope, threads};
    puts("1048575 nodes     pre-order   shuffled   ns per node");
    double t[3][2]; struct node *root[2];
    for (int l = 0; l < 2; l++) { pool = pools[l]; lay(l ? 3 : 0, n); root[l] = &pool[place[1]]; }
    once(calls, root[0], &want);
    for (int r = 0; r < 16; r++) for (int w = 0; w < 3; w++) for (int l = 0; l < 2; l++) {
        double x = once(walks[w], root[l], &answer); if (!r || x < t[w][l]) t[w][l] = x;
        if (answer != want) { puts("different answers"); return 1; }
    }
    for (int w = 0; w < 3; w++) printf("%-14s %10.1f %10.1f\n", name[w], t[w][0] / n, t[w][1] / n);
    double c[2]; for (int l = 0; l < 2; l++) { pool = pools[l]; corridor(l, most); root[l] = &pool[place[0]]; }
    once(down, root[0], &want);
    for (int r = 0; r < 8; r++) for (int l = 0; l < 2; l++) {
        double x = once(down, root[l], &answer); if (!r || x < c[l]) c[l] = x;
        if (answer != want) { puts("different answers"); return 1; }
    }
    printf("%-14s %10.1f %10.1f   (4194303 nodes, one way ahead)\n", "corridor", c[0] / most, c[1] / most);
}
