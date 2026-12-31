// The bytes of a std::string, short and long. Run: c++ -std=c++17 -o object object.cpp && ./object
#include <cstdio>
#include <cstring>
#include <string>
static int inside(const std::string &s) {                      // do the letters lie in the object itself?
    const char *me = (const char *)&s;
    return s.data() >= me && s.data() < me + sizeof s;
}
static void dump(const std::string &s) {
    unsigned char b[sizeof s];
    memcpy(b, &s, sizeof s);
    printf("\"%s\"\n  size %zu, capacity %zu, letters %s\n ", s.c_str(), s.size(), s.capacity(),
           inside(s) ? "inside the object" : "in a block of their own");
    for (size_t i = 0; i < sizeof s; i++)
        if (!inside(s) && i < 8) printf(i ? "" : " (8 bytes: the address)");
        else if (inside(s) && i > s.size() && i < 23) printf(" --");   // unused: leftovers
        else printf(" %02x", b[i]);
    printf("\n");
}
int main() {
    printf("sizeof(std::string) = %zu\n", sizeof(std::string));
    dump("Zo\u00eb");
    dump("Zo\u00eb & Finn, June 12");                          // 20 bytes
    dump(std::string(22, 'x'));
    dump(std::string(23, 'x'));
}
