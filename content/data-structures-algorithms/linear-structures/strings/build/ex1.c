// Exercise 1: a line in C that knows its length. Run: cc -o ex1 ex1.c && ./ex1
#include <stdio.h>
#include <string.h>
typedef struct { const char *at; size_t length; } line;          // the slip instead of the red blank

static int same(line a, line b) { return a.length == b.length && memcmp(a.at, b.at, a.length) == 0; }

int main(void) {
    const char galley[] = "Zo\u00eb & FinnMia & Tom";             // two lines without a gap
    line zoe = {galley, 11}, mia = {galley + 11, 9};
    printf("[%.*s] [%.*s]\n", (int)zoe.length, zoe.at, (int)mia.length, mia.at);
    printf("same: %d\n", same(zoe, mia));

    char small[11];                                              // and with the red blank: ask what was needed
    int needed = snprintf(small, sizeof small, "%.*s", (int)zoe.length, zoe.at);
    printf("snprintf needed %d places and %zu are there: %s\n", needed + 1, sizeof small,
           needed >= (int)sizeof small ? "refused" : small);
    return 0;
}
