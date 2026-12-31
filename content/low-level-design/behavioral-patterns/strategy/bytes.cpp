// What a handed-over rule looks like in memory. Started by bytes.py.
#include <cstdio>
#include <cstring>
#include <functional>
static void dump(const char *name, const void *p, size_t n) {
    unsigned char b[64]; memcpy(b, p, n);
    printf("%-34s %2zu bytes ", name, n);
    for (size_t i = 0; i < n && i < 8; i++) printf(" %02x", b[i]);
    puts(n > 8 ? " ..." : "");
}
struct Discount { int percent, from; };
static int price(int full, int hour, void *memory) {           // the C way: code and memory apart
    Discount *d = (Discount *)memory;
    return hour >= d->from ? full - full * d->percent / 100 : full;
}
int main() {
    int percent = 20, from = 17;
    auto evening = [percent, from](int full, int hour) { return hour >= from ? full - full * percent / 100 : full; };
    auto regular = [](int full, int) { return full; };
    int (*pointer)(int, int, void *) = price;
    Discount memory = {20, 17};
    std::function<int(int, int)> any = evening;
    printf("%-34s %2zu bytes  an address, different in each run\n", "C: function pointer", sizeof pointer);
    dump("C: what void * points to", &memory, sizeof memory);
    dump("C++: lambda with two values", &evening, sizeof evening);
    printf("%-34s %2zu byte   nothing to remember\n", "C++: lambda without values", sizeof regular);
    printf("%-34s %2zu bytes  holds any rule of this shape\n", "C++: std::function", sizeof any);
    if (evening(10200, 18) != 8160 || pointer(10200, 18, &memory) != 8160 || any(10200, 18) != 8160 || regular(10200, 18) != 10200) return 1;
}
