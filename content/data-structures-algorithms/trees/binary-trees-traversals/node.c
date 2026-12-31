// Seven nodes in memory, byte by byte, and the same tree as an array. cc -O1 node.c -o node && ./node
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <mach/mach.h>
#include <mach/mach_vm.h>
#include <malloc/malloc.h>
struct node { int64_t key; struct node *left, *right; };
_Static_assert(sizeof(struct node) == 24, "8 + 8 + 8");
struct small { int32_t key; struct small *left, *right; };        // a key of 4 bytes saves nothing
_Static_assert(sizeof(struct small) == 24, "4 + 4 of padding + 8 + 8");
struct index32 { int64_t key; uint32_t left, right; };            // numbers of nodes instead of addresses
_Static_assert(sizeof(struct index32) == 16, "8 + 4 + 4");
static struct node *pool; static int used;
static struct node *build(int low, int high) {
    if (low > high) return NULL;
    struct node *n = &pool[used++];
    n->key = (low + high) / 2;
    n->left = build(low, (int)n->key - 1);
    n->right = build((int)n->key + 1, high);
    return n;
}
int main(void) {
    mach_vm_address_t want = 0x8000000000;                         // a fixed place, so that every run shows the same addresses
    if (mach_vm_allocate(mach_task_self(), &want, 16384, VM_FLAGS_FIXED)) { puts("this address is taken here"); return 1; }
    pool = (struct node *)want;
    build(1, 7);
    puts("address        key                      left                     right");
    for (int i = 0; i < 7; i++) {
        printf("%p ", (void *)&pool[i]);
        for (int b = 0; b < 24; b++) printf("%s%02x", b % 8 ? " " : "  ", ((unsigned char *)&pool[i])[b]);
        puts("");
    }
    int64_t array[7] = {4, 2, 6, 1, 3, 5, 7};
    printf("the same tree as an array, no addresses: ");
    for (int i = 0; i < 7; i++) printf("%lld%s", (long long)array[i], i < 6 ? " " : "\n");
    printf("seven nodes %zu bytes, array %zu bytes\n", 7 * sizeof(struct node), sizeof array);
    void *one = malloc(24);
    printf("malloc(24) hands out %zu bytes\n", malloc_size(one));
    free(one);
}
