/* Break it: the hot part gets one field more. How many lines for a walk over all, and for 1,000 single pupils? */
#include "desk.h"
int main(void) {
    enum { N = 10000 };
    char *hot = room(N * 64);
    printf("%-26s %10s %14s\n", "hot part", "all 10,000", "1,000 pupils");
    static const struct { const char *name; int used, size; } H[] = {
        {"4 fields, 16 bytes", 16, 16}, {"5 fields, 20 bytes", 20, 20}, {"5 fields, padded to 32", 20, 32}, {"16 fields, 64 bytes", 64, 64}};
    for (int h = 0; h < 4; h++) {
        clear_desk(); for (int i = 0; i < N; i++) look(hot + (size_t)i * H[h].size, H[h].used);
        long all = trips, single = 0;
        for (int j = 0; j < 1000; j++) { clear_desk(); look(hot + j * 7919L % N * H[h].size, H[h].used); single += trips; }
        printf("%-26s %10ld %14ld\n", H[h].name, all, single);
    }
}
