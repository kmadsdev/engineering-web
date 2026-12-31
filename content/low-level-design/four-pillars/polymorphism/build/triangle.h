// A third kind, written later: a paddock with three corners and one right angle.
static double tri_area(const Pen *p)  { return p->a * p->b / 2; }               // a, b = the sides at the right angle
static double tri_fence(const Pen *p) { return p->a + p->b + hypot(p->a, p->b); }
static const Card triangle = { tri_area, tri_fence };
