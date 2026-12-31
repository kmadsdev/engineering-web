/* Step 2: five layouts of the same 10,000 pupils, three jobs, one answer */
#include "desk.h"
enum { N = 10000, LETTERS = 1000, BIRTHDAY = 1, MATH = 8, LANGUAGE = 9, TOTAL = 15 };
typedef struct { int32_t v[16]; } Folder;
typedef struct { int32_t v[16][16]; } Block;
static Folder *folder, *loose, **where;
static int32_t *sheet[16];
static Block *block;
static int32_t (*hot)[4], (*cold)[12];
static const int HOT[16] = {-1, 0, -1, -1, -1, -1, -1, -1, 1, 2, -1, -1, -1, -1, -1, 3};   /* field -> place in hot */

/* where field k of pupil i lies: this function IS the layout */
static int32_t *field(int layout, int i, int k) {
    switch (layout) {
    case 0: return &folder[i].v[k];
    case 1: return &sheet[k][i];
    case 2: return &block[i / 16].v[k][i % 16];
    case 3: if (HOT[k] >= 0) return &hot[i][HOT[k]];
            for (int f = 0, place = 0; ; f++) { if (f == k) return &cold[i][place]; place += HOT[f] < 0; }
    default: look(&where[i], sizeof where[i]); return &where[i]->v[k];
    }
}
static int32_t get(int l, int i, int k) { int32_t *p = field(l, i, k); look(p, 4); return *p; }
static void put(int l, int i, int k, int32_t x) { int32_t *p = field(l, i, k); look(p, 4); *p = x; }

static long birthdays(int l) { long c = 0; for (int i = 0; i < N; i++) c += get(l, i, BIRTHDAY) == 100; return c; }
static long marks(int l) { for (int i = 0; i < N; i++) put(l, i, TOTAL, get(l, i, MATH) + get(l, i, LANGUAGE)); return 0; }
static long letters(int l) {               /* k + 1 notices two fields that changed places */
    long s = 0;
    for (int j = 0; j < LETTERS; j++) { int i = j * 7919L % N; for (int k = 0; k < 16; k++) s += (long)get(l, i, k) * (k + 1) * (j + 1); }
    return s;
}
int main(void) {
    folder = room(N * 64); loose = room(N * 64); where = room(N * sizeof *where); block = room((N + 15) / 16 * sizeof *block);
    hot = room(N * 16); cold = room(N * 48);
    for (int k = 0; k < 16; k++) sheet[k] = room(N * 4);
    for (int i = 0; i < N; i++) {
        where[i] = &loose[i * 3331L % N];                       /* 3,331 and 10,000 share no factor: each place once */
        for (int k = 0; k < 16; k++) for (int l = 0; l < 5; l++)
            *field(l, i, k) = k == BIRTHDAY ? (i * 211 + 7) % 365 + 1 : (i * 31 + k * 17) % 100;
    }
    static const char *name[5] = {"folders", "sheets", "blocks of 16", "hot and cold", "loose folders"};
    long (*job[3])(int) = {birthdays, marks, letters}, want[3];
    printf("lines of %d bytes, for 10,000 pupils or 1,000 letters\n%-14s %10s %8s %8s\n", LINE, "layout", "birthdays", "marks", "letters");
    for (int l = 0; l < 5; l++) {
        printf("%-14s", name[l]);
        for (int j = 0; j < 3; j++) {
            long (*run)(int) = job[j]; clear_desk(); long answer = run(l);
            if (l == 0) want[j] = answer; else if (answer != want[j]) { puts(" WRONG"); return 1; }
            printf(" %*ld", j ? 8 : 10, trips);
        }
        puts("");
    }
    printf("all five agree: %ld birthdays on day 100, letters %ld\n", want[0], want[2]);
}
