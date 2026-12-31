// Deleting a tree: by the destructors of its links, and without a stack. c++ -O2 -std=c++17 drop.cpp -o drop && ./drop chain 1000
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <memory>
struct Node { long key; std::unique_ptr<Node> left, right; };
static std::unique_ptr<Node> corridor(long n) {
    std::unique_ptr<Node> top;
    while (n > 0) { auto p = std::make_unique<Node>(); p->key = n--; p->left = std::move(top); top = std::move(p); }
    return top;
}
static long cut_down(std::unique_ptr<Node> p) {                     // turns every left side up until there is none, then frees one node
    long freed = 0;
    while (p) {
        if (p->left) { auto l = std::move(p->left); p->left = std::move(l->right); l->right = std::move(p); p = std::move(l); }
        else { p = std::move(p->right); freed++; }
    }
    return freed;
}
int main(int argc, char **argv) {
    if (argc < 3) { puts("drop chain N, or drop turn N"); return 2; }
    auto tree = corridor(atol(argv[2]));
    if (!strcmp(argv[1], "turn")) printf("%ld nodes freed\n", cut_down(std::move(tree)));
    else { tree.reset(); puts("freed"); }
}
