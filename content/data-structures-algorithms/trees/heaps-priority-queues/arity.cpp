// Heaps with 2, 4 and 8 children: time for one pop and one push. Built and run by arity.py
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <memory>
#include <queue>
#include <vector>
struct Entry { uint64_t time, id; };
static inline bool earlier(const Entry& a, const Entry& b) { return a.time < b.time; }
struct Random { uint64_t s = 88172645463325252ull; uint64_t next() { s ^= s << 13; s ^= s >> 7; s ^= s << 17; return s; } };

enum How { SWAP, HOLE, JUMPS, BOTTOM };
// swap two entries; move a hole; the hole with a real branch per child; to the bottom first
template <int D, How H> struct Heap {
    Entry* room; Entry* a; size_t n = 0;
    explicit Heap(size_t most) {              // the first group of children starts on a 128-byte line
        room = (Entry*)aligned_alloc(128, (most + 16) * 16 / 128 * 128 + 128);
        a = room + (8 - 1);                   // place 1 at entry 8 of the room: byte 128
    }
    ~Heap() { free(room); }
    void push(Entry x) {
        size_t i = n++;
        while (i && earlier(x, a[(i - 1) / D])) { a[i] = a[(i - 1) / D]; i = (i - 1) / D; }
        a[i] = x;
    }
    size_t child(size_t c) const {
        size_t end = std::min(c + D, n), best = c;
        for (size_t k = c + 1; k < end; k++) {
            if (H == JUMPS) { if (earlier(a[k], a[best])) { asm volatile(""); best = k; } }
            else best = earlier(a[k], a[best]) ? k : best;
        }
        return best;
    }
    Entry pop() {
        Entry top = a[0], x = a[--n];
        size_t i = 0;
        if (H == SWAP) {
            a[0] = x;
            for (size_t c; (c = D * i + 1) < n; i = c) {
                c = child(c);
                if (!earlier(a[c], a[i])) break;
                std::swap(a[c], a[i]);
            }
        } else if (H == BOTTOM) {
            for (size_t c; (c = D * i + 1) < n; i = c) { c = child(c); a[i] = a[c]; }
            while (i && earlier(x, a[(i - 1) / D])) { a[i] = a[(i - 1) / D]; i = (i - 1) / D; }
            a[i] = x;
        } else {
            for (size_t c; (c = D * i + 1) < n; i = c) {
                c = child(c);
                if (!earlier(a[c], x)) break;
                a[i] = a[c];
            }
            a[i] = x;
        }
        return top;
    }
};
struct Library {
    struct Later { bool operator()(const Entry& a, const Entry& b) const { return a.time > b.time; } };
    std::priority_queue<Entry, std::vector<Entry>, Later> q;
    explicit Library(size_t) {}
    void push(Entry x) { q.push(x); }
    Entry pop() { Entry e = q.top(); q.pop(); return e; }
};
const uint64_t WIDE = 1ull << 40;
struct Test {
    uint64_t sum = 0;
    virtual ~Test() {}
    virtual double round(size_t steps) = 0;
};
template <class Q> struct Hold : Test {       // n entries: take the earliest out, put a later one in
    Q q; Random rnd;
    explicit Hold(size_t n) : q(n + 1) { for (size_t i = 0; i < n; i++) q.push({rnd.next() % WIDE, i}); }
    void run(size_t steps) { for (size_t i = 0; i < steps; i++) { Entry e = q.pop(); sum = sum * 31 + e.time; e.time += rnd.next() % WIDE; q.push(e); } }
    double round(size_t steps) override {     // the first half brings its own entries back into the cache
        run(steps);
        auto t0 = std::chrono::steady_clock::now();
        run(steps);
        return std::chrono::duration<double, std::nano>(std::chrono::steady_clock::now() - t0).count() / steps;
    }
};
template <class Q> std::unique_ptr<Test> make(size_t n) { return std::make_unique<Hold<Q>>(n); }
static double worst = 1;
static void row(size_t n, std::vector<std::unique_ptr<Test>> tests) {
    std::vector<std::vector<double>> t(tests.size());
    for (int r = 0; r < 21; r++)              // short rounds, and the heaps take turns
        for (size_t k = 0; k < tests.size(); k++) {
            t[k].push_back(tests[k]->round(50000));
            if (tests[k]->sum != tests[0]->sum) { printf("different answers\n"); exit(1); }    // the same times in the same order
        }
    printf("%10zu", n);
    for (auto& v : t) { std::sort(v.begin(), v.end()); worst = std::max(worst, v[10] / v[0]); printf(" %8.0f", v[0]); }
    printf("\n");
}
template <class... Q> void compare(size_t n) {
    std::vector<std::unique_ptr<Test>> tests;
    (tests.push_back(make<Q>(n)), ...);
    row(n, std::move(tests));
}
int main() {
    printf("   entries      d=2      d=4      d=8  priority_queue\n");
    for (int p = 10; p <= 24; p += 2) compare<Heap<2, HOLE>, Heap<4, HOLE>, Heap<8, HOLE>, Library>((size_t)1 << p);
    printf("two children  swap     hole    jumps   bottom\n");
    for (int p : {12, 22}) compare<Heap<2, SWAP>, Heap<2, HOLE>, Heap<2, JUMPS>, Heap<2, BOTTOM>>((size_t)1 << p);
    printf("middle round of a cell at most %.1f times its fastest\n", worst);
}
