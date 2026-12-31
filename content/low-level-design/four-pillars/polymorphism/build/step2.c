// Step 2: a third kind moves in. pens.h and shapes.h stay as they are.
#include "pens.h"
#include "shapes.h"
#include "triangle.h"
int main(void) {
    Pen c = { &circle, 3, 0 }, r = { &rect, 3, 4 }, t = { &triangle, 30, 40 };
    Pen row[] = { c, r, r, t, c, t, r, c, c, t, r, t };                         // the twelve doors of weighing day
    printf("12 pens, %.1f m2, all in the same loop\n", total_area(row, 12));
}
