// Two kinds. Each has its two functions and one card for all pens of its kind.
#define PI 3.14159265358979323846
static double circle_area(const Pen *p)  { return PI * p->a * p->a; }           // a = radius
static double circle_fence(const Pen *p) { return 2 * PI * p->a; }
static const Card circle = { circle_area, circle_fence };

static double rect_area(const Pen *p)  { return p->a * p->b; }                  // a, b = the two sides
static double rect_fence(const Pen *p) { return 2 * (p->a + p->b); }
static const Card rect = { rect_area, rect_fence };
