// What a call costs: the zoo counted recursively and with a stack of our own, and fib(40). calls.py compiles and runs it.
#include <stdio.h>
#include <time.h>
struct folder { const char *name; long photos; struct folder *child, *next; };
__attribute__((noinline)) long count(struct folder *f) {
    long total = f->photos;
    for (struct folder *c = f->child; c; c = c->next) total += count(c);
    return total;
}
__attribute__((noinline)) long count_loop(struct folder *f) {
    struct folder *todo[64]; int n = 1; long total = 0;
    todo[0] = f;
    while (n) {
        f = todo[--n]; total += f->photos;
        for (struct folder *c = f->child; c; c = c->next) todo[n++] = c;
    }
    return total;
}
__attribute__((noinline)) long fib(long n) { return n < 2 ? n : fib(n - 1) + fib(n - 2); }
static double now(void) { return clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
struct folder goats = {"goats", 9}, tortoises = {"tortoises", 4},
    reptiles = {"reptiles", 0, &tortoises, &goats}, owls = {"owls", 5}, parrots = {"parrots", 12, 0, &owls},
    birds = {"birds", 0, &parrots, &reptiles}, zoo = {"zoo", 0, &birds, 0};
int main(void) {
    enum { TIMES = 200000 };
    for (int way = 0; way < 2; way++) {
        double best = 1e18; long sum = 0;
        for (int run = 0; run < 100; run++) {
            double t = now();
            for (int i = 0; i < TIMES; i++) { struct folder *z = &zoo; __asm__ volatile("" : "+r"(z) : : "memory"); sum += way ? count_loop(z) : count(z); }
            t = now() - t; if (t < best) best = t;
        }
        printf("%-22s %6.1f ns for the zoo, %4.1f ns per folder%s\n", way ? "stack of our own" : "recursive", best / TIMES, best / TIMES / 7, sum == 600000000L ? "" : " WRONG");
    }
    double t = now(); long f = fib(40); t = now() - t;
    printf("fib(40) = %ld: %.2f s for 331,160,281 calls of the source, %.1f ns each\n", f, t / 1e9, t / 331160281);
}
