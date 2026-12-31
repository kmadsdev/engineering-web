// Adds up all orders in four layouts, and times the third line. Started by sum.py. Frees nothing, so that no layout gets used memory.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <random>
#include <string>
#include <vector>
struct Line { int64_t product, cents; int32_t quantity; };
struct Inside { int64_t id, customer, address, count; Line lines[4]; };                 // 128 bytes, all in one place
struct Block { int64_t id, customer, address; std::vector<Line> lines; };               // 48 bytes and one block
struct Single { int64_t id, customer, address; std::vector<Line*> lines; };             // 48 bytes, a block of addresses, three lines
static double now() { return std::chrono::duration<double, std::nano>(std::chrono::steady_clock::now().time_since_epoch()).count(); }
static volatile int64_t sink;
static const Line three[3] = {{31, 4200, 1}, {32, 2500, 2}, {33, 800, 3}};

static void sums() {
    const char* names[4] = {"inside the order", "one block per order", "single, neighbors", "single, scattered"};
    const int sizes[4] = {1000, 10000, 100000, 1000000};
    std::vector<Inside> a[4]; std::vector<Block> b[4]; std::vector<Single> c[4], d[4];
    std::mt19937 dice(1);
    for (int s = 0; s < 4; s++) {
        int n = sizes[s];
        a[s].resize(n); b[s].resize(n); c[s].resize(n); d[s].resize(n);
        for (int i = 0; i < n; i++) { a[s][i] = {i, 501, 4, 3, {three[0], three[1], three[2]}}; }
        for (int i = 0; i < n; i++) { b[s][i].lines.reserve(3); for (const Line& l : three) b[s][i].lines.push_back(l); }
        for (int i = 0; i < n; i++) { c[s][i].lines.reserve(3); for (const Line& l : three) c[s][i].lines.push_back(new Line(l)); }
        std::vector<Line*> places(3 * n);
        for (int i = 0; i < n; i++) d[s][i].lines.reserve(3);
        for (auto& p : places) p = new Line;
        std::shuffle(places.begin(), places.end(), dice);                               // the only difference to the row above
        for (int i = 0; i < 3 * n; i++) { *places[i] = three[i % 3]; d[s][i / 3].lines.push_back(places[i]); }
    }
    double best[4][4]; for (auto& r : best) for (double& t : r) t = 1e18;
    for (int round = 0; round < 9; round++)
        for (int s = 0; s < 4; s++)
            for (int k = 0; k < 4; k++) {
                int n = sizes[s], times = 1000000 / n; int64_t sum = 0; double start = now();
                for (int t = 0; t < times; t++) {
                    if (k == 0) for (const Inside& o : a[s]) for (int i = 0; i < o.count; i++) sum += o.lines[i].cents * o.lines[i].quantity;
                    if (k == 1) for (const Block& o : b[s]) for (const Line& l : o.lines) sum += l.cents * l.quantity;
                    if (k == 2) for (const Single& o : c[s]) for (const Line* l : o.lines) sum += l->cents * l->quantity;
                    if (k == 3) for (const Single& o : d[s]) for (const Line* l : o.lines) sum += l->cents * l->quantity;
                }
                double t = (now() - start) / 1e6; best[s][k] = std::min(best[s][k], t); sink = sum;
                if (sum != 11600LL * 1000000) { puts("WRONG SUM"); exit(1); }
            }
    printf("%-22s", "ns per order"); for (int n : sizes) printf("%10d", n); puts(" orders");
    for (int k = 0; k < 4; k++) { printf("%-22s", names[k]); for (int s = 0; s < 4; s++) printf("%10.1f", best[s][k]); puts(""); }
    printf("scattered against inside: %.1f times as long at 1000 orders, %.1f times at 1000000\n", best[0][3] / best[0][0], best[3][3] / best[3][0]);
}
static void third() {                                       // each part of the growth alone, for 500 orders at a time
    const int n = 500; static Line* old[n]; static Line* fresh[n];
    double best[4] = {1e18, 1e18, 1e18, 1e18};
    for (int round = 0; round < 4000; round++) {
        for (auto& p : old) { p = (Line*)malloc(48); memcpy(p, three, 48); }
        double t0 = now(); for (auto& p : fresh) p = (Line*)malloc(96);
        double t1 = now(); for (int i = 0; i < n; i++) { fresh[i][2] = three[2]; asm volatile("" ::: "memory"); }
        double t2 = now(); for (int i = 0; i < n; i++) { memcpy(fresh[i], old[i], 48); asm volatile("" ::: "memory"); }
        double t3 = now(); for (auto& p : old) free(p);
        double t4 = now(); for (auto& p : fresh) free(p);
        double t[4] = {t1 - t0, t2 - t1, t3 - t2, t4 - t3};
        for (int i = 0; i < 4; i++) best[i] = std::min(best[i], t[i] / n);
    }
    const char* names[4] = {"take a block of 96 bytes", "write line 3", "move 48 bytes", "free the old block"};
    double sum = 0; for (int i = 0; i < 4; i++) { sum += best[i]; printf("%-26s %5.1f ns, done after %5.1f ns\n", names[i], best[i], sum); }
}
int main(int argc, char** argv) { if (argc > 1 && std::string(argv[1]) == "third") third(); else sums(); }
