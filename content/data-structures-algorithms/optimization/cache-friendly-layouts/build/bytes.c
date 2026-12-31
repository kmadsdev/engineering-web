/* One pupil as the machine stores it: first in the order in which somebody wrote the fields down, then sorted by size */
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
typedef struct { char grade; double fees; char section; int32_t birthday; int16_t room; int64_t phone; char bus; } Written;
typedef struct { double fees; int64_t phone; int32_t birthday; int16_t room; char grade, section, bus; } Sorted;

static void dump(const char *name, const void *record, size_t size) {
    const unsigned char *b = record;
    printf("%s: %zu bytes\n", name, size);
    for (size_t i = 0; i < size; i++) {
        if (i % 8 == 0) printf("  %02zu ", i);
        printf(" %02x%s", b[i], i % 8 == 7 ? "\n" : "");
    }
}
int main(void) {
    Written w; Sorted s;
    memset(&w, 0xee, sizeof w); memset(&s, 0xee, sizeof s);  /* ee marks every byte that no field uses */
    w.grade = '7';  w.fees = 120.5;  w.section = 'B';  w.birthday = 100;  w.room = 204;  w.phone = 5550142;  w.bus = 1;
    s.grade = '7';  s.fees = 120.5;  s.section = 'B';  s.birthday = 100;  s.room = 204;  s.phone = 5550142;  s.bus = 1;
    dump("as written", &w, sizeof w);
    dump("sorted by size", &s, sizeof s);
    printf("offsets as written: grade %zu, fees %zu, section %zu, birthday %zu, room %zu, phone %zu, bus %zu\n", offsetof(Written, grade), offsetof(Written, fees),
           offsetof(Written, section), offsetof(Written, birthday), offsetof(Written, room), offsetof(Written, phone), offsetof(Written, bus));
}
