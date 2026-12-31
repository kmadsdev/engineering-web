// The two words of an interface value, rebuilt in C after Go's internal/abi/iface.go (go1.27.0).
// The order of the methods is Go's: sorted by name.
#include <stddef.h>
#include <stdint.h>
typedef struct { const void *bytes; long len; } Bytes;
typedef struct {
    const char *inter, *type;                  // which interface, which kind of store
    uint32_t hash, unused;
    void  (*delete)(void *self, const char *key);
    Bytes (*get)(void *self, const char *key);
    long  (*list)(void *self);
    void  (*put)(void *self, const char *key, Bytes data);
} Table;
typedef struct { const Table *table; void *data; } BlobStore;       // 16 bytes: what kind, and which one

void save_avatar(const BlobStore *app, Bytes picture) {              // app: the place where the program keeps its store
    app->table->put(app->data, "avatar/42", picture);
}
