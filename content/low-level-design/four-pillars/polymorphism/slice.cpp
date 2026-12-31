// A fault that takes hours: the pens are copied into a list of Pen. Started by slice.py.
#include <cstdio>
#include <memory>
#include <vector>
struct Pen {
    virtual ~Pen() = default;
    virtual double area() const { return 0; }                          // "nobody asks a plain pen"
};
struct Circle : Pen { double r; Circle(double r) : r(r) {} double area() const override { return 3.14159265358979323846 * r * r; } };
struct Rect : Pen { double a, b; Rect(double a, double b) : a(a), b(b) {} double area() const override { return a * b; } };

double by_copy(Pen pen) { return pen.area(); }                          // one & is missing
double by_reference(const Pen &pen) { return pen.area(); }

int main() {
    Circle circle(3); Rect rect(3, 4);
    printf("circle.area()          %6.2f\n", circle.area());
    printf("by_copy(circle)        %6.2f\n", by_copy(circle));
    printf("by_reference(circle)   %6.2f\n", by_reference(circle));

    std::vector<Pen> copies;                                            // room for Pen, and for nothing else
    copies.push_back(circle); copies.push_back(rect);
    double sum = 0;
    for (const Pen &pen : copies) sum += pen.area();
    printf("sum over the copies    %6.2f\n", sum);

    std::vector<std::unique_ptr<Pen>> pens;                             // room for addresses
    pens.push_back(std::make_unique<Circle>(circle)); pens.push_back(std::make_unique<Rect>(rect));
    sum = 0;
    for (const auto &pen : pens) sum += pen->area();
    printf("sum over the pointers  %6.2f\n", sum);
    printf("a Pen has %zu bytes, a Circle %zu, a Rect %zu\n", sizeof(Pen), sizeof(Circle), sizeof(Rect));
}
