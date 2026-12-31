// Order 1007: its bytes, its third line in slow motion, a kept address, and thousands of random rows. Started by native.py.
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <map>
#include <random>
#include <string>
#include <vector>
#include <sys/mman.h>

// A small allocator with the same addresses in every run. A freed block goes to the next one who asks for its size.
static char* top; static std::map<size_t, std::vector<void*>> freed; static bool loud;
static unsigned short_name(const void* p) { return unsigned(uintptr_t(p) & 0xffff); }
template <class T> struct Yard {
    using value_type = T;
    Yard() = default;
    template <class U> Yard(const Yard<U>&) {}
    T* allocate(size_t n) {
        if (!top) top = (char*)mmap((void*)0x8000000000, 1 << 20, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANON | MAP_FIXED, -1, 0) + 0x100;
        size_t bytes = n * sizeof(T); void* p;
        if (!freed[bytes].empty()) { p = freed[bytes].back(); freed[bytes].pop_back(); } else { p = top; top += (bytes + 15) / 16 * 16; }
        if (loud) printf("  take  %3zu bytes at %04x\n", bytes, short_name(p));
        return (T*)p;
    }
    void deallocate(T* p, size_t n) {
        if (loud) printf("  free  %3zu bytes at %04x\n", n * sizeof(T), short_name(p));
        freed[n * sizeof(T)].push_back(p);
    }
    bool operator==(const Yard&) const { return true; }
};

struct Customer { int64_t id; };
struct Address { int32_t berth, postcode; };
struct Line { int64_t product, cents; int32_t quantity; };
struct Order {
    int64_t id;
    const Customer* customer;               // somebody else's: only the address
    Address address;                        // a part, inside
    std::vector<Line, Yard<Line>> lines;    // parts too, in a block that only this order knows
    int64_t total() const { int64_t sum = 0; for (const Line& l : lines) sum += l.cents * l.quantity; return sum; }
};

static void dump(const char* name, const void* start, size_t size) {
    const unsigned char* b = (const unsigned char*)start;
    for (size_t i = 0; i < size; i += 24) {
        printf("%s +%-2zu ", name, i);
        for (int k = 0; k < 24; k++) printf(k % 8 ? " %02x" : "  %02x", b[i + k]);
        puts("");
    }
}
static Order* make(int lines) {
    Customer* marit = new (Yard<Customer>().allocate(1)) Customer{501};
    Order* o = new (Yard<Order>().allocate(1)) Order{1007, marit, {4, 1019}, {}};
    o->lines.reserve(2);
    o->lines.push_back({31, 4200, 1}); o->lines.push_back({32, 2500, 2});
    if (lines == 3) o->lines.push_back({33, 800, 3});
    return o;
}
static void bytes() {
    Order* o = make(3);
    printf("customer at %04x, order at %04x, lines at %04x\n", short_name(o->customer), short_name(o), short_name(o->lines.data()));
    dump("order", o, sizeof(Order));
    dump("lines", o->lines.data(), 3 * sizeof(Line));
}
static void third() {
    Order* o = make(2);
    const Line* kept = &o->lines[0];
    printf("before: %zu lines, room for %zu, block at %04x, total %lld\n", o->lines.size(), o->lines.capacity(), short_name(o->lines.data()), (long long)o->total());
    printf("kept:   the address of line 1, %04x\n", short_name(kept));
    loud = true; o->lines.push_back({33, 800, 3}); loud = false;
    printf("after:  %zu lines, room for %zu, block at %04x, total %lld\n", o->lines.size(), o->lines.capacity(), short_name(o->lines.data()), (long long)o->total());
    printf("kept:   still %04x, but line 1 is at %04x\n", short_name(kept), short_name(&o->lines[0]));
    std::vector<Line, Yard<Line>> next; next.reserve(2);          // the next order gets the free block
    next.push_back({77, 99900, 1});
    printf("later:  another order puts its first line at %04x. Kept now reads product %lld for %lld cents\n",
           short_name(next.data()), (long long)kept->product, (long long)kept->cents);
}
static void stale() {                                             // the same with the normal allocator
    std::vector<Line> lines; lines.reserve(2);
    lines.push_back({31, 4200, 1}); lines.push_back({32, 2500, 2});
    const Line* kept = &lines[0];
    lines.push_back({33, 800, 3});
    printf("line 1 costs %lld cents\n", (long long)kept->cents);
}

// Thousands of random rows. Each part has a number, and its end is counted.
static std::vector<int> ends;                                     // how often part n was freed
struct Part { size_t number = ends.size(); int64_t cents; explicit Part(int64_t c) : cents(c) { ends.push_back(0); } ~Part() { ends[number]++; } };
struct Owner {
    std::vector<Part*> parts;
    Owner() = default;
#ifndef SHALLOW                                                   // without these two lines the compiler copies the addresses
    Owner(const Owner& o) { for (Part* p : o.parts) parts.push_back(new Part(p->cents)); }
    Owner& operator=(const Owner&) = delete;
    Owner(Owner&& o) noexcept { parts.swap(o.parts); }
#endif
    void add(int64_t cents) { parts.push_back(new Part(cents)); }
    void remove(size_t i) { delete parts[i]; parts.erase(parts.begin() + i); }
    int64_t total() const { int64_t sum = 0; for (Part* p : parts) sum += p->cents; return sum; }
    ~Owner() { while (!parts.empty()) { delete parts.back(); parts.pop_back(); } }
};
static void rows() {
    std::mt19937 dice(1); size_t made = 0, copies = 0, moves = 0;
    for (int row = 0; row < 20000; row++) {
        ends.clear();
        { std::vector<Owner*> all{new Owner};
          for (int step = 0; step < 30; step++) {
            size_t i = dice() % all.size(); Owner& o = *all[i]; int64_t before = o.total();
            switch (dice() % 5) {
                case 0: case 1: o.add(dice() % 9000 + 1); break;
                case 2: if (!o.parts.empty()) o.remove(dice() % o.parts.size()); break;
                case 3: { Owner* c = new Owner(o); all.push_back(c); copies++; if (c->total() != before) { puts("WRONG COPY"); return; } break; }
                case 4: if (dice() % 2) { Owner* m = new Owner(std::move(o)); if (m->total() != before) { puts("WRONG MOVE"); return; } all.push_back(m); moves++; }
                        else { delete all[i]; all.erase(all.begin() + i); if (all.empty()) all.push_back(new Owner); }
            }
          }
          for (Owner* o : all) delete o; }
        for (int n : ends) if (n != 1) { printf("row %d: a part was freed %d times\n", row, n); return; }
        made += ends.size();
    }
    printf("20000 rows, %zu copies, %zu moves, %zu parts: each one freed exactly once\n", copies, moves, made);
}
static void pair() { Owner first; first.add(4200); Owner second(first); puts("copied"); fflush(stdout); }   // both end here

int main(int argc, char** argv) {
    std::string w = argc > 1 ? argv[1] : "";
    if (w == "bytes") bytes(); else if (w == "third") third(); else if (w == "stale" || w == "unwatched") stale();
    else if (w == "rows" || w == "rows-shallow") rows(); else if (w == "shallow") pair();
}
