// What one entry takes in C++: the blocks that malloc really hands out. Run: python3 start.py bytes.cpp
#include <cstdio>
#include <cstdlib>
#include <new>
#include <unordered_map>
#ifdef __APPLE__
#include <malloc/malloc.h>
#define REAL(p) malloc_size(p)
#else
#include <malloc.h>
#define REAL(p) malloc_usable_size(p)
#endif
static size_t handed_out = 0;
void *operator new(size_t n) { void *p = std::malloc(n); if (!p) std::abort(); handed_out += REAL(p); return p; }
void operator delete(void *p) noexcept { if (p) { handed_out -= REAL(p); std::free(p); } }
void operator delete(void *p, size_t) noexcept { operator delete(p); }

struct Node { Node *prev, *next; unsigned long long key; char value[1024]; };

struct Fits { Node *prev, *next; unsigned long long key; char value[1000]; };

int main() {
    std::unordered_map<unsigned long long, Node *> board;
    size_t start = handed_out;
    board.reserve(1000);
    size_t table = handed_out - start;
    for (unsigned long long k = 0; k < 1000; k++) board[1000000 + k] = nullptr;
    size_t pairs = handed_out - start - table;
    start = handed_out;
    for (auto &pair : board) { pair.second = new Node(); pair.second->key = pair.first; }
    size_t nodes = handed_out - start;
    Fits *fits = new Fits();
    printf("a node with a value of 1,024 bytes: %zu bytes of fields, malloc hands out %zu\n", sizeof(Node), nodes / 1000);
    printf("a node with a value of 1,000 bytes: %zu bytes of fields, malloc hands out %zu\n", sizeof(Fits), REAL(fits));
    printf("the map: a table of %zu places in %zu bytes, and %zu bytes for each pair of key and pointer\n", board.bucket_count(), table, pairs / 1000);
    printf("per entry: %zu + %zu + %zu / 1,000 = %.1f bytes\n", nodes / 1000, pairs / 1000, table, (nodes + pairs + table) / 1000.0);
    delete fits;
    for (auto &pair : board) delete pair.second;
}
