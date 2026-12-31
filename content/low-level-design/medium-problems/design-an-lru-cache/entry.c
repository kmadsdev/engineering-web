/* The four dancers as bytes in memory, before and after get(3). Run: python3 start.py entry.c */
#include <stdint.h>
#include <stdio.h>
#include <string.h>
#include <sys/mman.h>

struct node { struct node *prev, *next; uint64_t key; char value[16]; };        /* 40 bytes */

static void take_out(struct node *n) { n->prev->next = n->next; n->next->prev = n->prev; }
static void put_in_front(struct node *head, struct node *n) {
    n->prev = head; n->next = head->next; head->next->prev = n; head->next = n;
}
static void show(struct node *n, const struct node *old) {
    const unsigned char *now = (const unsigned char *)n, *was = (const unsigned char *)old;
    static const char *field[] = {"prev ", "next ", "key  ", "value", "     "};
    for (int row = 0; row < 5; row++) {
        if (row) printf("              %s ", field[row]);
        else printf("%012llx  %s ", (unsigned long long)(uintptr_t)n, field[row]);
        for (int i = 0; i < 8; i++) printf(" %02x", now[row * 8 + i]);
        puts(memcmp(now + row * 8, was + row * 8, 8) ? "   <- written" : "");
    }
}
int main(void) {
    /* a fixed address, so that every run prints the same bytes */
    char *room = mmap((void *)0x100000000000, 16384, PROT_READ | PROT_WRITE, MAP_PRIVATE | MAP_ANON, -1, 0);
    if (room != (char *)0x100000000000) { puts("this address is taken here, so the bytes would differ from the page"); return 1; }
    struct node *at[6], old[6];
    for (int i = 0; i < 6; i++) at[i] = (struct node *)(room + i * 0x40);
    struct node *head = at[0], *tail = at[1];
    head->next = tail; tail->prev = head;
    const int key[] = {1, 3, 7, 5}; const char *trick[] = {"cartwheel", "whistles", "handstand", "juggles"};
    for (int i = 0; i < 4; i++) { at[i + 2]->key = key[i]; strcpy(at[i + 2]->value, trick[i]); put_in_front(head, at[i + 2]); }
    const char *name[] = {"H", "T", "1", "3", "7", "5"};
    puts("entry 3 before get(3)");
    show(at[3], at[3]);
    for (int i = 0; i < 6; i++) old[i] = *at[i];
    take_out(at[3]); put_in_front(head, at[3]);
    puts("entry 3 after get(3)");
    show(at[3], &old[3]);
    puts("all pointers that get(3) has written, last 3 hex digits of each address");
    for (int i = 0; i < 6; i++) {
        if (at[i]->prev != old[i].prev) printf("  %s.prev  %03llx -> %03llx\n", name[i], (unsigned long long)(uintptr_t)old[i].prev & 0xfff, (unsigned long long)(uintptr_t)at[i]->prev & 0xfff);
        if (at[i]->next != old[i].next) printf("  %s.next  %03llx -> %03llx\n", name[i], (unsigned long long)(uintptr_t)old[i].next & 0xfff, (unsigned long long)(uintptr_t)at[i]->next & 0xfff);
    }
}
