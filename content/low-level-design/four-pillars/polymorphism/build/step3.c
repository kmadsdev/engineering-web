// Step 3: the table by hand has to give what a plain switch gives.
#include "pens.h"
#include "shapes.h"
#include "triangle.h"
#include "checks.h"
int main(void) {
    const Card *cards[3] = { &circle, &rect, &triangle };
    const double sizes[3][2] = { { 3, 0 }, { 3, 4 }, { 30, 40 } };
    int wrong = same_as_switch(cards, sizes) + twice_as_large(cards, sizes);
    puts(wrong ? "BROKEN" : "all good");
    return 0;
}
