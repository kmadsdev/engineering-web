/* Step 1: the birthdays of 1,000 pupils, once from folders and once from sheets */
#include "desk.h"
enum { N = 1000, FIELDS = 16, BIRTHDAY = 1 };
typedef struct { int32_t v[FIELDS]; } Folder;

int main(void) {
    Folder *folder = room(N * sizeof *folder);
    int32_t *birthdays = room(N * sizeof *birthdays);
    clear_desk();
    for (int i = 0; i < N; i++) look(&folder[i].v[BIRTHDAY], 4);
    printf("folders %5ld lines of %d bytes, %.1f %% of the bytes are birthdays\n", trips, LINE, 100.0 * N * 4 / (trips * LINE));
    clear_desk();
    for (int i = 0; i < N; i++) look(&birthdays[i], 4);
    printf("sheets  %5ld lines of %d bytes, %.1f %% of the bytes are birthdays\n", trips, LINE, 100.0 * N * 4 / (trips * LINE));
}
