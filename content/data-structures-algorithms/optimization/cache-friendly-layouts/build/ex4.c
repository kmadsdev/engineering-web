/* Exercise 4: a tile of 16 at a power of two, rescued by a copy: the tile is collected in 2 KiB of its own */
#include "desk.h"
int main(void) {
    enum { T = 16 };
    static const int SIZE[] = {256, 258, 512, 514};
    double *from = room(514 * 514 * 8), *to = room(514 * 514 * 8), *own = room(T * T * 8);
    for (int s = 0; s < 4; s++) {
        int n = SIZE[s];
        for (int i = 0; i < n * n; i++) from[i] = i;
        clear_desk();
        for (int I = 0; I < n; I += T) for (int J = 0; J < n; J += T) {
            int h = n - I < T ? n - I : T, w = n - J < T ? n - J : T;
            for (int i = 0; i < h; i++) for (int j = 0; j < w; j++) {      /* across the source, turned into our own tile */
                look(&from[(I + i) * n + J + j], 8); look(&own[j * T + i], 8);
                own[j * T + i] = from[(I + i) * n + J + j];
            }
            for (int j = 0; j < w; j++) for (int i = 0; i < h; i++) {      /* and out again, row by row */
                look(&own[j * T + i], 8); look(&to[(J + j) * n + I + i], 8);
                to[(J + j) * n + I + i] = own[j * T + i];
            }
        }
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) if (to[j * n + i] != i * n + j) { puts("WRONG"); return 1; }
        printf("%5d %6.2f lines per number\n", n, (double)trips / n / n);
    }
}
