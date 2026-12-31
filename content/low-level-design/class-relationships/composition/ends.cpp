// Who goes first? A boat with four parts, and one whose third part can't be built. Started by ends.py.
#include <cstdio>
#include <cstring>
#include <stdexcept>
struct Part {
    const char* name;
    Part(const char* n, bool broken = false) : name(n) { if (broken) { printf("  %s: failed\n", name); throw std::runtime_error(name); } printf("  + %s\n", name); }
    ~Part() { printf("  - %s\n", name); }
};
struct Boat {
    Part hull{"hull"}, stove{"stove"}, gas, cable{"cable"};
    explicit Boat(bool broken) : gas("gas bottle", broken) { puts("  boat ready"); }
    ~Boat() { puts("  boat closes"); }
};
int main(int argc, char** argv) {
    bool broken = argc > 1 && !strcmp(argv[1], "half");
    try { Boat boat(broken); } catch (const std::exception& e) { printf("  caught: no %s\n", e.what()); }
}
