/* A price list of 63,000 entries read as in the report of 2021: one sscanf per entry from the middle of the text, and a search through all earlier entries.
   Entries, one call per entry, and the numbers in them are invented. Built and run by bench.py */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e3 + t.tv_nsec / 1e6; }
static uint64_t mix(uint64_t x) { x ^= x >> 33; x *= 0xff51afd7ed558ccdULL; x ^= x >> 33; x *= 0xc4ceb9fe1a85ec53ULL; return x ^ x >> 33; }
typedef struct { uint64_t *hash; void *item; } entry;
#define SLOTS (1 << 17)

int main(void) {
    printf("%8s %6s %10s %10s %14s %10s %8s\n", "entries", "MB", "sscanf ms", "strtol ms", "checks", "list ms", "hash ms");
    for (int n = 7875; n <= 63000; n *= 2) {
        size_t room = (size_t)n * 200 + 1;
        char *text = malloc(room), *end = text;
        int *at = malloc(n * sizeof *at);
        long want = 0, one = 0, two = 0;
        for (int i = 0; i < n; i++) {
            end += snprintf(end, room - (end - text), "{\"key\":\"WP_WCT_TINT_%06d\",\"price\":", i);
            at[i] = (int)(end - text);
            want += 10000 + i;
            end += snprintf(end, room - (end - text), "%d,\"statName\":\"CHAR_KIT_FM_PURCHASE20\",\"storageType\":\"BITFIELD\",\"bitShift\":7,\"bitSize\":1,\"category\":[\"CATEGORY_WEAPON_MOD\"]},", 10000 + i);
        }
        double t0 = now();
        for (int i = 0; i < n; i++) { int price = 0; sscanf(text + at[i], "%d", &price); one += price; }
        double t1 = now();
        for (int i = 0; i < n; i++) two += strtol(text + at[i], NULL, 10);
        double t2 = now();
        if (one != want || two != want) { puts("WRONG PRICES"); return 1; }

        entry *list = malloc(n * sizeof *list);
        long checks = 0; int count = 0;
        double t3 = now();
        for (int i = 0; i < n; i++) {
            uint64_t h = mix(i + 1); int found = 0;
            for (int j = 0; j < count; j++) { if (*list[j].hash == h) { found = 1; break; } }
            checks += count;
            if (!found) { list[count].hash = malloc(sizeof h); *list[count].hash = h; list[count++].item = text; }
        }
        double t4 = now();
        uint64_t *slot = calloc(SLOTS, sizeof *slot); int kept = 0;
        double t5 = now();
        for (int i = 0; i < n; i++) {
            uint64_t h = mix(i + 1); size_t s = h & (SLOTS - 1);
            while (slot[s] && slot[s] != h) s = (s + 1) & (SLOTS - 1);
            if (!slot[s]) { slot[s] = h; kept++; }
        }
        double t6 = now();
        if (count != n || kept != n) { puts("LOST AN ENTRY"); return 1; }
        printf("%8d %6.2f %10.1f %10.2f %14ld %10.1f %8.2f\n", n, (end - text) / 1e6, t1 - t0, t2 - t1, checks, t4 - t3, t6 - t5);
        fflush(stdout);
    }
    return 0;
}
