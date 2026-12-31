// Exercise 3: weighing day. How often does Kwabena have to fetch a scale?
#include <assert.h>
#include <stdio.h>
#include <string.h>
static int fetches(const char *doors) {
    int n = 0; char hand = 0;                                                    // nothing in his hand at the start
    for (; *doors; doors++) if (*doors != hand) { hand = *doors; n++; }
    return n;
}
static void day(const char *name, const char *doors) {
    int f = fetches(doors), minutes = 4 * f + 2 * (int)strlen(doors);            // 4 to change the scale, 2 to weigh
    printf("%-14s %s  %2d fetches  %2d minutes\n", name, doors, f, minutes);
}
int main(void) {
    assert(fetches("") == 0 && fetches("P") == 1 && fetches("PDP") == 3);
    day("as they came", "PDDHPHDPPHDH");
    day("by species", "PPPPDDDDHHHH");
}
