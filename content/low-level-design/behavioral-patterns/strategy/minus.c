// return a - b, on purpose with an overflow. Built with -fwrapv, or C doesn't say what happens. Started by minus.py.
#include <stdio.h>
#include <stdlib.h>
static int minus(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }
static int right(const void *a, const void *b) {
    int x = *(const int *)a, y = *(const int *)b;
    return (x > y) - (x < y);
}
static int lazy(const void *a, const void *b) { return *(const int *)a > *(const int *)b; }
int main(void) {
    const int v[4] = {-2000000000, 14, 22, 2000000000};
    int wrong = 0, orders = 0, first[4], after[4];
    printf("-2000000000 - 2000000000 = %d\n", minus(&v[0], &v[3]));
    for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++) for (int c = 0; c < 4; c++) {
        int d = 6 - a - b - c;                      // every order of the four numbers once
        if (a == b || a == c || b == c) continue;
        int one[] = {v[a], v[b], v[c], v[d]}, two[] = {v[a], v[b], v[c], v[d]}, in[] = {v[a], v[b], v[c], v[d]};
        qsort(one, 4, sizeof(int), minus);
        qsort(two, 4, sizeof(int), right);
        int bad = 0;
        for (int i = 0; i < 4; i++) { bad |= one[i] != v[i]; if (two[i] != v[i]) abort(); }
        if (bad && !wrong++) for (int i = 0; i < 4; i++) { first[i] = in[i]; after[i] = one[i]; }
        orders++;
    }
    printf("C, a - b:              %d of %d orders end up wrong\n", wrong, orders);
    printf("  such as              %d %d %d %d -> %d %d %d %d\n", first[0], first[1], first[2], first[3], after[0], after[1], after[2], after[3]);
    printf("C, (a > b) - (a < b):  0 of %d\n", orders);
    int kg[5] = {14, 9, 22, 17, 11};
    qsort(kg, 5, sizeof(int), lazy);
    printf("C, a > b:              14 9 22 17 11 -> %d %d %d %d %d\n", kg[0], kg[1], kg[2], kg[3], kg[4]);
}
