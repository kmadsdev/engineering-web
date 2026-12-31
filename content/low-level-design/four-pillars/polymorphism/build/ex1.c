// Exercise 1: a fourth kind, the ring-shaped track on which the donkey walks. No old file changes.
#include "pens.h"
static double ring_area(const Pen *p)  { return 3.14159265358979 * (p->a * p->a - p->b * p->b); }   // a = outer radius, b = inner radius
static double ring_fence(const Pen *p) { return 2 * 3.14159265358979 * (p->a + p->b); }              // one fence outside, one inside
static const Card ring = { ring_area, ring_fence };
int main(void) {
    Pen track = { &ring, 10, 7 }, none = { &ring, 10, 10 };
    printf("track %.1f m2, fence %.1f m, width 0: %.1f m2\n", total_area(&track, 1), track.card->fence(&track), total_area(&none, 1));
}
