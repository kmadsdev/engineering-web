// The zoo as records in memory, and the function of the page in C. frame.py compiles it and shows its frames.
#include <stdio.h>
struct folder { const char *name; long photos; struct folder *child, *next; };

__attribute__((noinline)) long count(struct folder *f) {
    long total = f->photos;
    for (struct folder *c = f->child; c; c = c->next)
        total += count(c);
    return total;
}

struct folder goats = {"goats", 9}, tortoises = {"tortoises", 4},
    reptiles = {"reptiles", 0, &tortoises, &goats}, owls = {"owls", 5}, parrots = {"parrots", 12, 0, &owls},
    birds = {"birds", 0, &parrots, &reptiles}, zoo = {"zoo", 0, &birds, 0};

int main(void) { printf("%ld photos\n", count(&zoo)); }
