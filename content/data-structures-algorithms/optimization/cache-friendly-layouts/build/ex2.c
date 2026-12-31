/* Exercise 2: four fields, three orders */
#include <stdint.h>
#include <stdio.h>
struct a { int8_t open; int64_t id; int8_t paid; int32_t price; };
struct b { int64_t id; int32_t price; int8_t open, paid; };
struct c { int32_t price; int8_t open, paid; int64_t id; };
int main(void) { printf("a %zu, b %zu, c %zu bytes, the fields alone 14\n", sizeof(struct a), sizeof(struct b), sizeof(struct c)); }
