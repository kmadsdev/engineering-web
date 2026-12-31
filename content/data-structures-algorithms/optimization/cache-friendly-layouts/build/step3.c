/* Step 3: the order of loops. First the scene's 64 x 64 pairs, then a matrix that's turned */
#include "desk.h"
static double *from, *to;
static void turn(int n, int tile) {
    for (int I = 0; I < n; I += tile) for (int J = 0; J < n; J += tile)
        for (int i = I; i < I + tile && i < n; i++) for (int j = J; j < J + tile && j < n; j++) {
            look(&from[i * n + j], 8); look(&to[j * n + i], 8);
            to[j * n + i] = from[i * n + j];
        }
}
int main(void) {
    /* a desk with two places: 4 boxes of year 5, 4 of year 6, 16 folders in each */
    long one_by_one = 0, box_by_box = 0; int left = -1, right = -1;
    for (int a = 0; a < 64; a++) for (int b = 0; b < 64; b++) {
        if (a / 16 != left) { left = a / 16; one_by_one++; }
        if (b / 16 != right) { right = b / 16; one_by_one++; }
    }
    left = right = -1;
    for (int A = 0; A < 4; A++) for (int B = 0; B < 4; B++) for (int a = A * 16; a < A * 16 + 16; a++) for (int b = B * 16; b < B * 16 + 16; b++) {
        if (a / 16 != left) { left = a / 16; box_by_box++; }
        if (b / 16 != right) { right = b / 16; box_by_box++; }
    }
    printf("4,096 pairs: %ld boxes pupil by pupil, %ld box by box\n\n", one_by_one, box_by_box);

    static const int SIZE[] = {256, 258, 512, 514}, TILE[] = {1 << 20, 32, 16, 8};
    from = room(514 * 514 * 8); to = room(514 * 514 * 8);
    printf("turning n x n doubles, lines of %d bytes per number\n%5s %10s %8s %8s %8s\n", LINE, "n", "no tiles", "32", "16", "8");
    for (int s = 0; s < 4; s++) {
        int n = SIZE[s];
        printf("%5d", n);
        for (int t = 0; t < 4; t++) {
            for (int i = 0; i < n * n; i++) from[i] = i;
            clear_desk(); turn(n, TILE[t]);
            for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (to[j * n + i] != i * n + j) { puts(" WRONG"); return 1; }
            printf(" %*.2f", t ? 8 : 10, (double)trips / n / n);
        }
        puts("");
    }
}
