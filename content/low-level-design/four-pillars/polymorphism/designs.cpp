// One sum of areas in five designs, three of them also with four sums side by side, each over the same 65,536 pens. Started by speed.py.
#include <cstdint>
#include <cmath>
#include <cstdio>
#include <ctime>
#include <new>
#include <vector>
constexpr int MANY = 65536; constexpr double PI = 3.14159265358979323846;
struct Pen { virtual double area() const = 0; };
struct Circle : Pen { double r; Circle(double r) : r(r) {} double area() const override; };
struct Rect : Pen { double a, b; Rect(double a, double b) : a(a), b(b) {} double area() const override; };
struct Triangle : Pen { double a, b; Triangle(double a, double b) : a(a), b(b) {} double area() const override; };
double Circle::area() const { return PI * r * r; }
double Rect::area() const { return a * b; }
double Triangle::area() const { return a * b * 0.5; }
struct Tagged { int64_t kind; double a, b; };                         // 24 bytes, like the largest object above
typedef double (*Area)(const Tagged *);
static double c_area(const Tagged *p) { return PI * p->a * p->a; }
static double r_area(const Tagged *p) { return p->a * p->b; }
static double t_area(const Tagged *p) { return p->a * p->b * 0.5; }
static const Area by_kind[3] = { c_area, r_area, t_area };
struct Row {
    alignas(16) char room[MANY][24]; const Pen *pens[MANY]; Tagged tagged[MANY];
    std::vector<double> r; std::vector<Tagged> rects, tris;          // one array per kind
    std::vector<const Pen *> view; std::vector<Tagged> flat;           // the mixed row once more, as vectors
};
#define WAY __attribute__((noinline)) static double
WAY virtual_calls(const Row &x) { double s = 0; for (const Pen *p : x.pens) s += p->area(); return s; }
WAY own_table(const Row &x) { double s = 0; for (const Tagged &p : x.tagged) s += by_kind[p.kind](&p); return s; }
static inline double area(const Tagged &p) {
    switch (p.kind) { case 0: return PI * p.a * p.a; case 1: return p.a * p.b; case 2: return p.a * p.b * 0.5; }
    return NAN;
}
WAY with_switch(const Row &x) { double s = 0; for (const Tagged &p : x.tagged) s += area(p); return s; }
static const double factor[3] = { PI, 1, 0.5 };                       // no function to choose, only a number
WAY one_formula(const Row &x) { double s = 0; for (const Tagged &p : x.tagged) s += factor[p.kind] * p.a * p.b; return s; }
WAY per_kind(const Row &x) {
    double s = 0;
    for (double r : x.r) s += PI * r * r;
    for (const Tagged &p : x.rects) s += p.a * p.b;
    for (const Tagged &p : x.tris) s += p.a * p.b * 0.5;
    return s;
}
template <class V, class F> static inline double four(const V &v, F f) {   // four sums side by side
    double s0 = 0, s1 = 0, s2 = 0, s3 = 0; size_t i = 0;
    for (; i + 4 <= v.size(); i += 4) { s0 += f(v[i]); s1 += f(v[i + 1]); s2 += f(v[i + 2]); s3 += f(v[i + 3]); }
    for (; i < v.size(); i++) s0 += f(v[i]);
    return s0 + s1 + s2 + s3;
}
WAY per_kind_four(const Row &x) {
    return four(x.r, [](double r) { return PI * r * r; }) + four(x.rects, [](const Tagged &p) { return p.a * p.b; })
         + four(x.tris, [](const Tagged &p) { return p.a * p.b * 0.5; });
}
WAY virtual_four(const Row &x) { return four(x.view, [](const Pen *p) { return p->area(); }); }
WAY formula_four(const Row &x) { return four(x.flat, [](const Tagged &p) { return factor[p.kind] * p.a * p.b; }); }
static double now() { timespec t; clock_gettime(CLOCK_UPTIME_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static uint32_t dice = 42;
static uint32_t roll() { dice ^= dice << 13; dice ^= dice >> 17; dice ^= dice << 5; return dice; }
int main() {
    static Row mixed, sorted;
    int count[3] = {}, kinds[MANY], at = 0;
    for (int &k : kinds) count[k = roll() % 3]++;
    for (Row *x : { &mixed, &sorted }) {
        for (int i = 0, k = 0, left = count[0]; i < MANY; i++) {
            if (x == &sorted) while (left == 0) left = count[++k];
            left--;
            int kind = x == &mixed ? kinds[i] : k;
            double a = 1 + at % 7, b = 1 + at % 5; at++;
            x->tagged[i] = { kind, a, kind ? b : a };                      // a circle's radius stands there twice
            x->pens[i] = kind == 0 ? (Pen *)new (x->room[i]) Circle(a) : kind == 1 ? (Pen *)new (x->room[i]) Rect(a, b) : new (x->room[i]) Triangle(a, b);
            x->view.push_back(x->pens[i]); x->flat.push_back(x->tagged[i]);
            if (kind == 0) x->r.push_back(a); else (kind == 1 ? x->rects : x->tris).push_back({ kind, a, b });
        }
    }
    double (*ways[8])(const Row &) = { virtual_calls, own_table, with_switch, one_formula, per_kind, virtual_four, formula_four, per_kind_four };
    const char *names[8] = { "virtual call", "table of one's own", "switch", "one formula", "one array per kind", "virtual, 4 sums", "formula, 4 sums", "per kind, 4 sums" };
    double best[2][8]; const Row *rows[2] = { &mixed, &sorted };
    for (int o = 0; o < 2; o++) for (int w = 0; w < 8; w++) {
        best[o][w] = 1e30;
        double got = ways[w](*rows[o]), want = virtual_calls(*rows[o]);
        if (std::fabs(got - want) > 1e-9 * want) { printf("%s gives another sum\n", names[w]); return 1; }
    }
    volatile double sink;
    for (int k = 0; k < 500; k++) for (int o = 0; o < 2; o++) for (int w = 0; w < 8; w++) {
        double start = now(); sink = ways[w](*rows[o]);
        double t = (now() - start) / MANY;
        if (t < best[o][w]) best[o][w] = t;
    }
    (void)sink;
    printf("same sum in all eight\n%-20s   mixed    by kind\n", "");
    for (int w = 0; w < 8; w++) printf("%-20s %5.2f ns  %5.2f ns\n", names[w], best[0][w], best[1][w]);
}
