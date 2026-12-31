// One name goes, a new one comes, again and again: what happens to the depth? cc -O2 hibbard.c -o hibbard && ./hibbard
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
struct node { uint64_t key; struct node *left, *right; };
static uint64_t s; static uint64_t dice(void) { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s * 0x2545F4914F6CDD1DULL; }
static struct node *root, *spare;
static void plant(uint64_t key) {
    struct node **at = &root; while (*at) at = key < (*at)->key ? &(*at)->left : &(*at)->right;
    struct node *new = spare; spare = NULL; if (!new) new = malloc(sizeof *new);
    *new = (struct node){key, NULL, NULL}; *at = new;
}
static void dig_out(uint64_t key, int previous) {                        // previous: the heir is the name before, not the one after
    struct node **at = &root; while ((*at)->key != key) at = key < (*at)->key ? &(*at)->left : &(*at)->right;
    struct node *node = *at, **from, *heir;
    if (!node->left) heir = node->right; else if (!node->right) heir = node->left;
    else if (previous) { from = &node->left; while ((*from)->right) from = &(*from)->right; heir = *from; *from = heir->left; heir->left = node->left; heir->right = node->right; }
    else { from = &node->right; while ((*from)->left) from = &(*from)->left; heir = *from; *from = heir->right; heir->right = node->right; heir->left = node->left; }
    *at = heir; spare = node;
}
static long signs(struct node *p, int depth) { return p ? depth + signs(p->left, depth + 1) + signs(p->right, depth + 1) : 0; }
static void clear(struct node *p) { if (p) { clear(p->left); clear(p->right); free(p); } }
enum { STEPS = 8 };
static void run(int n, int trees, int rule, double *mean) {              // rule 0: always the next name, 1: next and previous take turns
    uint64_t *key = malloc(sizeof *key * (size_t)n); memset(mean, 0, sizeof(double) * (STEPS + 1)); s = 20;
    for (int t = 0; t < trees; t++) {
        root = NULL; for (int i = 0; i < n; i++) plant(key[i] = dice());
        for (int step = 0; step <= STEPS; step++) {
            mean[step] += (double)signs(root, 1) / n / trees;
            if (step < STEPS) for (long i = 0; i < (long)n * n / 4; i++) { int j = (int)(dice() % (uint64_t)n); dig_out(key[j], rule && i % 2); plant(key[j] = dice()); }
        }
        clear(root); free(spare); spare = NULL;
    }
    free(key);
}
int main(void) {
    int n[] = {256, 1024, 2048}, trees[] = {40, 6, 2}; double mean[2][3][STEPS + 1];
    for (int i = 0; i < 3; i++) for (int rule = 0; rule < 2; rule++) run(n[i], trees[i], rule, mean[rule][i]);
    puts("signs on average    always the next name    next and previous in turn\npairs / n^2       256    1024    2048       256    1024    2048");
    for (int k = 0; k <= STEPS; k++) {
        printf("%11.2f  ", k / 4.0);
        for (int rule = 0; rule < 2; rule++) { for (int i = 0; i < 3; i++) printf("%8.1f", mean[rule][i][k]); printf("  "); }
        puts("");
    }
}
