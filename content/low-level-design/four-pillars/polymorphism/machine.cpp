// Pieces whose machine code the page shows. Compiled, never run. Started by machine.py.
struct Pen { virtual double area() const; virtual double fence() const; };
struct Circle : Pen { double r; double area() const override { return 3.0 * r * r; } };
struct Rect : Pen { double a, b; double area() const override { return a * b; } };
struct Triangle : Pen { double a, b; double area() const override { return a * b * 0.5; } };
struct Last final : Pen { double r; double area() const override { return 3.0 * r * r; } };
struct Tagged { long kind; double a, b; };

extern "C" void first_in_file() {}
double open_class(const Circle *p) { return p->area() + 1; }
double final_class(const Last *p) { return p->area() + 1; }
double choose(const Tagged *p) {
    switch (p->kind) { case 0: return 3.0 * p->a * p->a; case 1: return p->a * p->b; case 2: return p->a * p->b * 0.5; }
    return 0;
}
double one_loop(const Pen *const *p, int n) { double s = 0; for (int i = 0; i < n; i++) s += p[i]->area(); return s; }
template <class T> __attribute__((noinline)) double copied_loop(const T *p, int n) { double s = 0; for (int i = 0; i < n; i++) s += p[i].T::area(); return s; }
template double copied_loop<Circle>(const Circle *, int);
template double copied_loop<Rect>(const Rect *, int);
template double copied_loop<Triangle>(const Triangle *, int);
