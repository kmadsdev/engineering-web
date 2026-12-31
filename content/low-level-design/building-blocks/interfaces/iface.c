// Prints three interface values byte by byte, and calls put through two of them. Started by iface.py.
#include <assert.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>
#include "iface.h"
typedef struct { long blobs, last; } Memory;
typedef struct { const char *folder; long writes; } Disk;
static void mem_put(void *self, const char *k, Bytes d) { Memory *m = self; m->blobs++; m->last = d.len; printf("  MemoryStore.put ran: %s, %ld bytes\n", k, d.len); }
static void disk_put(void *self, const char *k, Bytes d) {
    Disk *s = self;
    if (!s) { printf("  DiskStore.put ran, but there is no store: self is 0\n"); return; }
    s->writes++; printf("  DiskStore.put ran: %s/%s, %ld bytes\n", s->folder, k, d.len);
}
static void show(const char *name, BlobStore s) {
    unsigned char b[16]; memcpy(b, &s, 16);
    printf("%-10s", name);
    for (int i = 0; i < 16; i++) printf("%s%02x", i == 8 ? " | " : i ? " " : "", b[i]);
    printf("   is it nil? %s\n", s.table == NULL ? "yes" : "no");
}
int main(void) {
    // A fixed place in memory, so that every run prints the same addresses.
    char *place = mmap((void *)0x7000000000, 16384, PROT_READ | PROT_WRITE, MAP_ANON | MAP_PRIVATE, -1, 0);
    if (place != (char *)0x7000000000) { printf("this address is taken here\n"); return 0; }
    Table *mem = (Table *)(place + 0x100), *disk = (Table *)(place + 0x200);
    *mem  = (Table){ .inter = "BlobStore", .type = "*MemoryStore", .put = mem_put };
    *disk = (Table){ .inter = "BlobStore", .type = "*DiskStore", .put = disk_put };
    Memory *m = (Memory *)(place + 0x1000);
    assert(sizeof(BlobStore) == 16 && sizeof(Table) == 56 && offsetof(Table, put) == 48);
    printf("one value %zu bytes, one table %zu bytes, put at offset %zu\n", sizeof(BlobStore), sizeof(Table), offsetof(Table, put));
    BlobStore memory = { mem, m }, nil = { 0 }, typed_nil = { disk, NULL };
    show("memory", memory); show("nil", nil); show("typed nil", typed_nil);
    printf("save_avatar(memory)\n"); save_avatar(&memory, (Bytes){ "", 18000 });
    printf("save_avatar(typed nil)\n"); save_avatar(&typed_nil, (Bytes){ "", 18000 });
}
