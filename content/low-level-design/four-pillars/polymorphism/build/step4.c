// Break it: the two entries on the circle's card are swapped. The compiler says nothing, both have the same type.
#include "pens.h"
#include "shapes.h"
#include "triangle.h"
#include "checks.h"
int main(void) {
    static const Card swapped = { circle_fence, circle_area };
    const Card *cards[3] = { &swapped, &rect, &triangle };
    const double usual[3][2] = { { 3, 0 }, { 3, 4 }, { 30, 40 } }, unlucky[3][2] = { { 2, 0 }, { 3, 6 }, { 6, 8 } };
    static const Card twice = { rect_area, rect_area };
    const Card *doubled[3] = { &circle, &twice, &triangle };
    puts("circle with radius 3:");
    same_as_switch(cards, usual);
    twice_as_large(cards, usual);
    puts("circle with radius 2:");
    same_as_switch(cards, unlucky);
    twice_as_large(cards, unlucky);
    puts("rectangle with area in both entries:");
    same_as_switch(doubled, usual);
    twice_as_large(doubled, usual);
}
