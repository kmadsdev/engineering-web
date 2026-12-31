/* desk.h: a cache that only counts. It holds SETS x WAYS lines, and in each set the line unused for longest leaves */
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#ifndef LINE
#define LINE 64                       /* bytes per line. 64 x 8 x 64 bytes = 32 KiB, the L1 cache of REF-M */
#endif
#ifndef SETS
#define SETS 64
#endif
#ifndef WAYS
#define WAYS 8
#endif
static uintptr_t desk[SETS][WAYS];
static long trips, guessed;           /* guessed: the line before it is still here, so a helper could have known */

static int place(uintptr_t line) {
    for (int w = 0; w < WAYS; w++) if (desk[line % SETS][w] == line) return w;
    return -1;
}
static void look(const void *p, size_t bytes) {
    uintptr_t line = (uintptr_t)p / LINE, end = ((uintptr_t)p + bytes - 1) / LINE;
    for (; line <= end; line++) {
        uintptr_t *set = desk[line % SETS];
        int w = place(line);
        if (w < 0) { trips++; guessed += place(line - 1) >= 0; w = WAYS - 1; }
        for (; w > 0; w--) set[w] = set[w - 1];
        set[0] = line;                /* the newest stands in front */
    }
}
static void clear_desk(void) { memset(desk, 0, sizeof desk); trips = guessed = 0; }
static void *room(size_t bytes) {     /* zeroed memory that begins at a multiple of 16 KiB */
    size_t whole = (bytes + 16383) / 16384 * 16384;
    void *p = aligned_alloc(16384, whole);
    if (!p) { puts("no memory"); exit(1); }
    return memset(p, 0, whole);
}
