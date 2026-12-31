/* The same n additions over three layouts: an array, a linked list whose nodes lie in order, the same list with its nodes in random order. Built and run by bench.py */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <time.h>
typedef struct node { int64_t value; struct node *next; } node;
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static uint64_t state = 41;
static double jump;
static uint64_t dice(void) { state ^= state << 13; state ^= state >> 7; state ^= state << 17; return state; }

static int64_t sum_array(int64_t *a, long n) { int64_t s = 0; for (long i = 0; i < n; i++) s += a[i]; return s; }
static int64_t sum_list(node *p) { int64_t s = 0; for (; p; p = p->next) s += p->value; return s; }

int main(void) {
    double before = 0;
    for (double start = now(); now() - start < 3e8;) { }               /* 0.3 s of work, until the clock of the processor is up */
    printf("%11s %9s %14s %14s\n", "n", "array ns", "list, in order", "list, shuffled");
    for (long n = 1 << 10; n <= 1 << 24; n <<= 2) {
        int64_t *a = malloc(n * sizeof *a);
        node *p = malloc(n * sizeof *p), *q = malloc(n * sizeof *q);         /* p in order, q shuffled */
        uint32_t *order = malloc(n * sizeof *order);
        int64_t right = 0;
        for (long i = 0; i < n; i++) { a[i] = i; p[i].value = i; p[i].next = i + 1 < n ? p + i + 1 : NULL; order[i] = i; right += i; }
        int turns = n < 1 << 18 ? (1 << 18) / n : 1;            /* the clock ticks every 41 ns, so short sums are taken many times */
        for (long i = n - 1; i > 0; i--) { long j = dice() % (i + 1); uint32_t t = order[i]; order[i] = order[j]; order[j] = t; }
        for (long i = 0; i < n; i++) { q[order[i]].value = i; q[order[i]].next = i + 1 < n ? q + order[i + 1] : NULL; }
        double best[3] = {1e18, 1e18, 1e18};
        for (int r = 0; r < 9; r++) {
            for (int layout = 0; layout < 3; layout++) {               /* the three take turns */
                node *head = layout == 2 ? q + order[0] : p;
                int64_t s = 0;
                double start = now();
                for (int k = 0; k < turns; k++) {
                    __asm__ volatile("" : : "r"(a), "r"(head) : "memory");
                    s += layout == 0 ? sum_array(a, n) : sum_list(head);
                }
                double spent = (now() - start) / turns / n;
                if (s != right * turns) { puts("WRONG SUM"); return 1; }
                if (spent < best[layout]) best[layout] = spent;
            }
        }
        printf("%11ld %9.2f %14.2f %14.2f\n", n, best[0], best[1], best[2]);
        if (n == 1 << 18) before = best[2];
        if (n == 1 << 20) jump = 4 * best[2] / before;
        free(a); free(p); free(q); free(order);
    }
    printf("shuffled, from 262144 to 1048576: 4 times the elements, %.0f times the time\n", jump);
    return 0;
}
