// Step 1: a table of methods by hand. Two kinds of pens, one loop that knows neither.
#include "pens.h"
#include "shapes.h"
int main(void) {
    Pen pens[] = { { &circle, 3, 0 }, { &rect, 3, 4 }, { &rect, 5, 2 } };
    for (int i = 0; i < 3; i++) printf("pen %d  %6.2f m2\n", i + 1, pens[i].card->area(&pens[i]));
    printf("total  %6.2f m2\n", total_area(pens, 3));
}
