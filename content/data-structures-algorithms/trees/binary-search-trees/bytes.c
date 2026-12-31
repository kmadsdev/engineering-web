// The eight nodes byte by byte, the lines that a search touches, and what a deletion changes. cc -O2 bytes.c -o bytes && ./bytes
#include <mach/mach.h>
#include <mach/mach_vm.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>
struct node { int64_t key; void *value; struct node *left, *right; int64_t count; };
static struct node *pool; static int used;
static void plant(struct node **at, int64_t key) {
    while (*at) { (*at)->count++; at = key < (*at)->key ? &(*at)->left : &(*at)->right; }
    *at = &pool[used++]; **at = (struct node){.key = key, .value = (void *)(uintptr_t)(0x9000000000 + key * 0x100), .count = 1};
}
static void dump(const unsigned char *old) {
    puts("address       key          value        left         right        count");
    for (int i = 0; i < used; i++) {
        if (old && !memcmp(&pool[i], old + 40 * i, 40)) continue;                              // after the deletion: only nodes that changed
        const unsigned char *b = (const unsigned char *)&pool[i]; printf("0x%llx ", (unsigned long long)(uintptr_t)b);
        for (int f = 0; f < 5; f++) { int changed = old && memcmp(b + 8 * f, old + 40 * i + 8 * f, 8); printf(changed ? "[" : " "); for (int k = 0; k < 5; k++) printf("%02x", b[8 * f + k]); printf(changed ? "]" : " "); }
        puts("");
    }
}
static void lines(struct node *p, int64_t key) {
    printf("search %lld:", (long long)key);
    while (p) {
        uintptr_t a = (uintptr_t)p - (uintptr_t)pool, side = a + (key < p->key ? 16 : 24);
        printf("  node %lld line %lu", (long long)p->key, a / 64); if (key != p->key && side / 64 != a / 64) printf(" and %lu", side / 64);
        if (key == p->key) { puts("  found"); return; }
        p = key < p->key ? p->left : p->right;
    }
    puts("  not here");
}
int main(void) {
    mach_vm_address_t where = 0x8000000000;
    if (mach_vm_allocate(mach_task_self(), &where, 1 << 14, VM_FLAGS_FIXED)) { puts("address taken"); return 1; }
    pool = (struct node *)where; struct node *root = NULL; int64_t keys[] = {50, 30, 70, 20, 40, 60, 80, 35};
    for (int i = 0; i < 8; i++) plant(&root, keys[i]);
    dump(NULL); lines(root, 35); lines(root, 65);
    unsigned char old[320]; memcpy(old, pool, 320);
    struct node *gone = root, *parent = gone->right, *heir = parent->left;                   // 50, 70, 60
    parent->count--; parent->left = heir->right; heir->left = gone->left; heir->right = parent; heir->count = gone->count - 1; root = heir;
    printf("50 is deleted. Two nodes change, here in []. The root link was 0x%llx and is 0x%llx\n", (unsigned long long)(uintptr_t)gone, (unsigned long long)(uintptr_t)root);
    dump(old);
}
