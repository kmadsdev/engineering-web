// The 17th append with addresses, the bytes of a std::vector, a stale pointer, a size that is cut. Started by native.py.
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <map>
#include <string>
#include <vector>
#include <sys/mman.h>

// A small allocator with the same addresses in every run: a freed block is given to the next one who asks for its size.
static char* top; static std::map<size_t, std::vector<void*>> freed; static bool loud;
template <class T> struct Rooms {
    using value_type = T;
    T* allocate(size_t n) {
        if (!top) top = (char*)mmap((void*)0x8000000000, 1 << 20, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANON | MAP_FIXED, -1, 0);
        size_t bytes = n * sizeof(T); auto& same = freed[bytes]; void* p;
        if (same.empty()) { p = top; top += bytes; } else { p = same.back(); same.pop_back(); }
        if (loud) printf("  allocate %3zu bytes at %p\n", bytes, p);
        return (T*)p;
    }
    void deallocate(T* p, size_t n) { if (loud) printf("  free     %3zu bytes at %p\n", n * sizeof(T), (void*)p); freed[n * sizeof(T)].push_back(p); }
    bool operator==(const Rooms&) const { return true; }
};
using Choir = std::vector<int64_t, Rooms<int64_t>>;

static void hex(const char* name, const void* p, size_t n) {
    auto b = (const unsigned char*)p; printf("%-10s", name);
    for (size_t i = 0; i < n; i++) printf("%s%02x", i % 8 ? " " : i ? " | " : "", b[i]);
    puts("");
}
static void move() {
    Choir choir; loud = true;
    for (int i = 0; i < 16; i++) { if (choir.size() == choir.capacity()) printf("append %d\n", i + 1); choir.push_back(100 + i); }
    int64_t* note = &choir[12];
    printf("note: singer on seat 12 is at %p, value %lld\nappend 17\n", (void*)note, (long long)*note);
    choir.push_back(116);
    printf("array: seat 12 is at %p, value %lld\n", (void*)&choir[12], (long long)choir[12]);
    puts("another vector asks for 16 seats"); Choir chess; chess.reserve(16);
    for (int i = 0; i < 16; i++) chess.push_back(900 + i);
    printf("note: %p holds %lld\n", (void*)note, (long long)*note); loud = false;
}
static void bytes() {
    Choir choir; for (int i = 0; i < 17; i++) choir.push_back(100 + i);
    printf("sizeof(vector) = %zu, length %zu, capacity %zu\n", sizeof choir, choir.size(), choir.capacity());
    hex("vector", &choir, 24); hex("seat 12", &choir[12], 8); hex("seat 16", &choir[16], 8);
}
static void stale() {                                   // with -fsanitize=address it stops here, "unwatched" is the same without it
    std::vector<int64_t> choir; for (int i = 0; i < 16; i++) choir.push_back(100 + i);
    int64_t* note = &choir[12]; choir.push_back(116);
    printf("the note reads %lld\n", (long long)*note);
}
static void caps() {                                    // capacity after each growth, for a million appends
    std::vector<int64_t> v; size_t last = 0;
    for (int i = 0; i < 1000000; i++) { v.push_back(i); if (v.capacity() != last) printf("%zu ", last = v.capacity()); }
    puts("");
}
static void cut() {                                     // Stagefright: size_t had 32 bits on these phones
    using size32 = uint32_t; const size32 SIZE32_MAX = 0xffffffff;
    for (uint64_t chunk : {uint64_t(100), uint64_t(0xffffffff), uint64_t(0x1ffffffff)}) {
        size32 size = 1;
        bool patch1 = SIZE32_MAX - chunk <= size;       // the check of the first patch: chunk makes it a sum in 64 bits
        size32 wanted = size + chunk;                   // what new uint8_t[...] was asked for
        bool strict = chunk > SIZE32_MAX || SIZE32_MAX - chunk <= size;
        printf("size 1 + chunk 0x%-9llx -> block of %3u bytes, first patch: %-7s strict check: %s\n", (unsigned long long)chunk, wanted, patch1 ? "refused" : "passed", strict ? "refused" : "passed");
    }
}
int main(int argc, char** argv) { std::string w = argc > 1 ? argv[1] : ""; if (w == "move") move(); else if (w == "bytes") bytes(); else if (w == "stale" || w == "unwatched") stale(); else if (w == "caps") caps(); else cut(); }
