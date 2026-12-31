/* One register of pupils in five layouts, three jobs. python3 measure.py layouts jobs | sizes | check */
#include "common.h"
enum { ID, BIRTHDAY, CLASS, STREET, HOUSE, CITY, PHONE, DOCTOR, MATH, LANGUAGE, SCIENCE, ART, SPORT, ABSENT, FEES, TOTAL };
typedef struct { int32_t v[16]; } Folder;                                /* 64 bytes: one pupil, all fields */
typedef struct { int32_t v[16][16]; } Block;                             /* 1 KiB: 16 pupils, field by field */
typedef struct { int32_t birthday, math, language, total; } Hot;         /* 16 bytes */
typedef struct { int32_t v[12]; } Cold;                                  /* 48 bytes */
static const int COLD[12] = {ID, CLASS, STREET, HOUSE, CITY, PHONE, DOCTOR, SCIENCE, ART, SPORT, ABSENT, FEES};

static Folder *folders, *loose; static Folder **where; static int32_t *sheet[16]; static Block *blocks; static Hot *hot; static Cold *cold;
static uint32_t *order;
#define NOINLINE __attribute__((noinline))
#define COUNT(name, how, field) NOINLINE static int64_t name(int n) { int32_t c = 0; how for (int i = 0; i < n; i++) c += (field) == 100; return c; }
#define MARKS(name, how, tot, a, b) NOINLINE static int64_t name(int n) { how for (int i = 0; i < n; i++) (tot) = (a) + (b); return 0; }
#define PLAIN
COUNT(count_folders, PLAIN, folders[i].v[BIRTHDAY])
COUNT(count_loose, PLAIN, where[i]->v[BIRTHDAY])
COUNT(count_hot, PLAIN, hot[i].birthday)
COUNT(count_hot1, SCALAR, hot[i].birthday)
NOINLINE static int64_t count_sheets(int n) { int32_t *b = sheet[BIRTHDAY], c = 0; for (int i = 0; i < n; i++) c += b[i] == 100; return c; }
NOINLINE static int64_t count_sheets1(int n) { int32_t *b = sheet[BIRTHDAY], c = 0; SCALAR for (int i = 0; i < n; i++) c += b[i] == 100; return c; }
NOINLINE static int64_t count_blocks(int n) {
    int32_t c = 0;
    for (int k = 0; k < n / 16; k++) for (int i = 0; i < 16; i++) c += blocks[k].v[BIRTHDAY][i] == 100;
    return c;
}
MARKS(marks_folders, PLAIN, folders[i].v[TOTAL], folders[i].v[MATH], folders[i].v[LANGUAGE])
MARKS(marks_loose, PLAIN, where[i]->v[TOTAL], where[i]->v[MATH], where[i]->v[LANGUAGE])
MARKS(marks_hot, PLAIN, hot[i].total, hot[i].math, hot[i].language)
NOINLINE static int64_t marks_sheets(int n) { int32_t *restrict t = sheet[TOTAL], *a = sheet[MATH], *b = sheet[LANGUAGE]; for (int i = 0; i < n; i++) t[i] = a[i] + b[i]; return 0; }
NOINLINE static int64_t marks_blocks(int n) {
    for (int k = 0; k < n / 16; k++) for (int i = 0; i < 16; i++) blocks[k].v[TOTAL][i] = blocks[k].v[MATH][i] + blocks[k].v[LANGUAGE][i];
    return 0;
}
/* one pupil, whole: the factor k + 1 notices two fields that changed places */
#define LETTER(name, GET) NOINLINE static int64_t name(int n) { int64_t s = 0; for (int j = 0; j < n; j++) { uint32_t i = order[j]; int64_t one = 0; GET s += one * (i % 1000 + 1); } return s; }
#define ALL(expr) for (int k = 0; k < 16; k++) one += (int64_t)(expr) * (k + 1);
LETTER(letter_folders, ALL(folders[i].v[k]))
LETTER(letter_loose, ALL(where[i]->v[k]))
LETTER(letter_sheets, ALL(sheet[k][i]))
LETTER(letter_blocks, ALL(blocks[i / 16].v[k][i % 16]))
LETTER(letter_hot, one = (int64_t)hot[i].birthday * (BIRTHDAY + 1) + (int64_t)hot[i].math * (MATH + 1) + (int64_t)hot[i].language * (LANGUAGE + 1) + (int64_t)hot[i].total * (TOTAL + 1);
       for (int k = 0; k < 12; k++) one += (int64_t)cold[i].v[k] * (COLD[k] + 1);)

/* the same letters, but the next pupil is known only when this letter is done */
static volatile int64_t zero;
#define ALONE(name, GET) NOINLINE static int64_t name(int n) { int64_t s = 0, one = 0, z = zero; for (int j = 0; j < n; j++) { uint32_t i = order[j] + (uint32_t)(one & z); one = 0; GET s += one * (i % 1000 + 1); } return s; }
ALONE(alone_folders, ALL(folders[i].v[k]))
ALONE(alone_loose, ALL(where[i]->v[k]))
ALONE(alone_sheets, ALL(sheet[k][i]))
ALONE(alone_blocks, ALL(blocks[i / 16].v[k][i % 16]))
ALONE(alone_hot, one = (int64_t)hot[i].birthday * (BIRTHDAY + 1) + (int64_t)hot[i].math * (MATH + 1) + (int64_t)hot[i].language * (LANGUAGE + 1) + (int64_t)hot[i].total * (TOTAL + 1);
      for (int k = 0; k < 12; k++) one += (int64_t)cold[i].v[k] * (COLD[k] + 1);)

static void fill(int n) {                  /* the same pupils in all five */
    folders = room(n * sizeof *folders); loose = room(n * sizeof *loose); where = malloc(n * sizeof *where);
    blocks = room((n + 15) / 16 * sizeof *blocks); hot = room(n * sizeof *hot); cold = room(n * sizeof *cold);
    for (int k = 0; k < 16; k++) sheet[k] = room(n * 4);
    uint32_t *place = shuffled(n);
    for (int i = 0; i < n; i++) {
        where[i] = &loose[place[i]];
        for (int k = 0; k < 16; k++) {
            int32_t x = k == ID ? i : k == BIRTHDAY ? (int32_t)(dice() % 365) + 1 : k == TOTAL ? 0 : (int32_t)(dice() % 100);
            folders[i].v[k] = where[i]->v[k] = sheet[k][i] = blocks[i / 16].v[k][i % 16] = x;
        }
        hot[i] = (Hot){folders[i].v[BIRTHDAY], folders[i].v[MATH], folders[i].v[LANGUAGE], 0};
        for (int k = 0; k < 12; k++) cold[i].v[k] = folders[i].v[COLD[k]];
    }
    order = shuffled(n);
}
typedef int64_t (*Job)(int);
static struct { const char *name; Job count, marks, letter, alone; } L[] = {
    {"folders", count_folders, marks_folders, letter_folders, alone_folders}, {"sheets", count_sheets, marks_sheets, letter_sheets, alone_sheets},
    {"blocks of 16", count_blocks, marks_blocks, letter_blocks, alone_blocks}, {"hot and cold", count_hot, marks_hot, letter_hot, alone_hot},
    {"loose folders", count_loose, marks_loose, letter_loose, alone_loose}};

int main(int argc, char **argv) {
    const char *what = argc > 1 ? argv[1] : "check";
    double start = now();
    if (!strcmp(what, "check")) {          /* every layout, every size: the same three answers */
        for (int n = 16; n <= 4096; n *= 2) {
            fill(n);
            int64_t a = count_folders(n), b = (marks_folders(n), letter_folders(n));
            for (int l = 0; l < 5; l++) {
                L[l].marks(n);
                if (L[l].count(n) != a || L[l].letter(n) != b || L[l].alone(n) != b) { printf("%s differs at %d\n", L[l].name, n); return 1; }
            }
            if (count_sheets1(n) != a || count_hot1(n) != a) return puts("one at a time differs"), 1;
            if (n == 4096) printf("9 sizes from 16 to 4,096 pupils: 5 layouts, the same answers. At 4,096: %lld birthdays, letters %lld\n", (long long)a, (long long)b);
        }
        return 0;
    }
    if (!strcmp(what, "jobs")) {
        int n = 1000000, few = 100000; double t[5][4] = {{0}}, one[2] = {0};
        fill(n); int rounds = 0;
        for (; now() - start < 11e9; rounds++) {
            for (int l = 0; l < 5; l++) for (int j = 0; j < 4; j++) {
                Job f = j == 0 ? L[l].count : j == 1 ? L[l].marks : j == 2 ? L[l].letter : L[l].alone; int m = j >= 2 ? few : n;
                empty_desk(); double a = now(); sink = f(m); keep(&t[l][j], (now() - a) / m);
            }
            empty_desk(); double a = now(); sink = count_sheets1(n); keep(&one[0], (now() - a) / n);
            empty_desk(); a = now(); sink = count_hot1(n); keep(&one[1], (now() - a) / n);
        }
        printf("1,000,000 pupils, ns per pupil, smallest of %d rounds, caches emptied before each run\n", rounds);
        printf("%-30s %10s %8s %8s %14s\n", "layout", "birthdays", "marks", "letters", "letters alone");
        for (int l = 0; l < 5; l++) printf("%-30s %10.2f %8.2f %8.1f %14.1f\n", L[l].name, t[l][0], t[l][1], t[l][2], t[l][3]);
        printf("%-30s %10.2f\n%-30s %10.2f\n", "sheets, one number at a time", one[0], "hot, one number at a time", one[1]);
        double saved = (t[0][0] - t[1][0]) * n, listed = t[1][2] - t[0][2], alone = t[1][3] - t[0][3];
        printf("one pass over the sheets saves %.2f ms\n", saved / 1e6);
        printf("a letter costs %.0f ns more if its number is known beforehand: equal at %.0f letters per pass\n", listed, saved / listed);
        printf("a letter costs %.0f ns more if it waits for the one before: equal at %.0f letters per pass\n", alone, saved / alone);
    } else {
        static const int N[] = {1000, 4000, 16000, 64000, 256000, 1000000, 4000000, 8000000}; double t[8][4] = {{0}}; int rounds = 0;
        fill(N[7]);                        /* smaller registers are the first pupils of the large one */
        static Folder **far[8];
        for (int s = 0; s < 8; s++) {      /* loose folders of a small register lie close together too */
            far[s] = malloc(N[s] * sizeof **far); uint32_t *p = shuffled(N[s]);
            for (int i = 0; i < N[s]; i++) far[s][i] = &loose[p[i]];
            free(p);
        }
        Job f[4] = {count_folders, count_loose, count_sheets1, count_sheets};
        for (; now() - start < 12e9; rounds++) for (int s = 0; s < 8; s++) for (int l = 0; l < 4; l++) {
            int n = N[s], times = n < 1000000 ? 1000000 / n : 1; where = far[s];
            sink = f[l](n); double a = now();
            for (int k = 0; k < times; k++) sink = f[l](n);
            keep(&t[s][l], (now() - a) / times / n);
        }
        printf("birthdays, ns per pupil, smallest of %d rounds, second and later passes\n%9s %9s %9s %12s %9s\n", rounds, "pupils", "folders", "loose", "sheets, one", "sheets");
        for (int s = 0; s < 8; s++) printf("%9d %9.2f %9.2f %12.2f %9.2f\n", N[s], t[s][0], t[s][1], t[s][2], t[s][3]);
    }
    printf("clock %.2f GHz\n", clock_ghz());
}
