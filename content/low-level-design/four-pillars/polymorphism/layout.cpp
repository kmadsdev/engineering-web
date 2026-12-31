// What lies in memory: two circles, a rectangle, and the tables they point to. Started by layout.py.
#include <cstdio>
#include <cstring>
#include <cxxabi.h>
#include <dlfcn.h>
struct Pen { virtual double area() const = 0; virtual double fence() const = 0; };
struct Circle : Pen { double r; Circle(double r) : r(r) {} double area() const override; double fence() const override; };
struct Rect : Pen { double a, b; Rect(double a, double b) : a(a), b(b) {} double area() const override; double fence() const override; };
struct Bare { double r; };                                             // a circle without any virtual method
double Circle::area() const { return 3.14159265358979323846 * r * r; }
double Circle::fence() const { return 2 * 3.14159265358979323846 * r; }
double Rect::area() const { return a * b; }
double Rect::fence() const { return 2 * (a + b); }

static const char *name(const void *p) {                               // whose address is this?
    static char text[200]; Dl_info i;
    if (!p || !dladdr(p, &i) || i.dli_saddr != p) return "?";
    int bad; char *s = abi::__cxa_demangle(i.dli_sname, nullptr, nullptr, &bad);
    snprintf(text, sizeof text, "%s", bad ? i.dli_sname : s); return text;
}
static void show(const char *what, const Pen *p, size_t size) {
    const void *const *table; memcpy(&table, p, 8);                     // the first 8 bytes of the object
    printf("%s, %zu bytes\n   0  -> table of %s\n", what, size, what[0] == 'c' ? "Circle" : "Rect");
    for (size_t at = 8; at < size; at += 8) { double d; memcpy(&d, (const char *)p + at, 8); printf("  %2zu  %g\n", at, d); }
}
static void table(const char *what, const Pen *p) {
    const void *const *t; memcpy(&t, p, 8);
    printf("table of %s\n -16  %ld\n", what, (long)t[-2]);
    for (int i = -1; i < 2; i++) printf("%4d  %s\n", i * 8, name(t[i]));
}
int main() {
    Circle one(3), two(5); Rect r(3, 4);
    show("circle one", &one, sizeof one); show("rect", &r, sizeof r);
    table("Circle", &one); table("Rect", &r);
    printf("both circles point to the same table: %s\n", memcmp(&one, &two, 8) ? "no" : "yes");
    printf("a circle without virtual methods: %zu bytes\n", sizeof(Bare));
}
