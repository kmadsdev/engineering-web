// A store compiled with version 1 of the interface, called by code compiled with version 2.
// Started by slots.py. What it does is undefined behavior: another compiler may do something else.
#include <cstdio>
struct BlobStore {
    virtual void put(const char* key) = 0;
#if VERSION == 2
    virtual void copy(const char* key) = 0;     // added in the middle
#endif
    virtual void get(const char* key) = 0;
    virtual void remove(const char* key) = 0;
};
BlobStore* open_store();
// One pointer for each base class with virtual methods: 8 bytes with one, 16 with two.
struct Other { virtual void other() = 0; };
struct Both : BlobStore, Other { };
static_assert(sizeof(BlobStore) == 8 && sizeof(Both) == 16);
#ifdef STORE
struct DiskStore : BlobStore {
    void put(const char* key) override { printf("ran put %s\n", key); }
    void get(const char* key) override { printf("ran get %s\n", key); }
    void remove(const char* key) override { printf("ran remove %s\n", key); }
};
BlobStore* open_store() { static DiskStore s; return &s; }
#else
int main() {
    BlobStore* s = open_store();
    printf("caller says put:  "); s->put("avatar/42");
    printf("caller says copy: "); s->copy("avatar/42");
    printf("caller says get:  "); s->get("avatar/42");
}
#endif
