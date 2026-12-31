// Makes one block of memory longer again and again, and times each growth. Started by growth.py
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#ifdef __APPLE__
#include <sys/mman.h>
#include <mach/mach.h>
#include <mach/mach_vm.h>
static int pieces(char *p, size_t len) {                      // of how many pieces is this block, for the system?
    mach_vm_address_t at = (mach_vm_address_t)p, end = at + len;
    int n = 0;
    while (at < end) {
        mach_vm_size_t size; natural_t depth = 0; vm_region_submap_info_data_64_t info;
        mach_msg_type_number_t count = VM_REGION_SUBMAP_INFO_COUNT_64;
        if (mach_vm_region_recurse(mach_task_self(), &at, &size, &depth, (vm_region_recurse_info_t)&info, &count)) break;
        if (at < end) n++;
        at += size;
    }
    return n;
}
static void cut(char *p) {                                    // 3,200 pieces without any growth: every second page gets another setting
    for (size_t i = 0; i < 3200; i += 2) minherit(p + i * 16384, 16384, VM_INHERIT_NONE);
}
#else
static void cut(char *p) { (void)p; }
static int pieces(char *p, size_t len) { (void)p; (void)len; return 0; }
#endif
#define PAGE 16384
#define ROUND 400
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e6 + t.tv_nsec / 1e3; }
int main(void) {
    enum { PLAIN, COPY, CUT };
    struct { size_t start, step; int kind; const char *name; } rows[] = {
        {2, 1, PLAIN, "2 MB, 16 KB each"}, {104, 1, PLAIN, "104 MB, 16 KB each"}, {2, 16, PLAIN, "2 MB, 256 KB each"},
        {2, 1, COPY, "2 MB, copied after 1,600"}, {104, 1, CUT, "104 MB, cut up before"}};
    printf("%-26s%8s%8s%8s%8s   pieces\n", "starts with, grows by", "800", "1,600", "2,400", "3,200");
    for (int k = 0; k < 5; k++) {
        size_t len = rows[k].start * 1000000 / PAGE * PAGE, step = rows[k].step * PAGE;
        char *p = malloc(len);
        memset(p, 1, len);
        if (rows[k].kind == CUT) cut(p);
        int before = pieces(p, len);
        printf("%-26s", rows[k].name);
        for (int round = 0; round < 8; round++) {
            if (rows[k].kind == COPY && round == 4) {         // same text, same number of growths, but one new block
                char *q = malloc(len);
                memcpy(q, p, len);
                p = q;
            }
            double t = now();
            for (int i = 0; i < ROUND; i++) {
                p = realloc(p, len + step);
                p[len] = 1;                                   // use the new page
                len += step;
            }
            if (round % 2) printf("%8.1f", (now() - t) / ROUND);
        }
        printf("   %d -> %d\n", before, pieces(p, len));     // nothing is freed: malloc would use an old block with its pieces again
    }
    return 0;
}
