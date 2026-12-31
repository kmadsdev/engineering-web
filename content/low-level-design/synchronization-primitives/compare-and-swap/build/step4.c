// Step 4: only 100 tickets. Run: step4 loop, or step4 blind
#include <assert.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <string.h>

enum { TICKETS = 100, BUYERS = 8, WISHES = 1000 };
static atomic_int sold, highest, handed_out;
static int blind;

static int take(int n) {                                    // 1: they're yours. 0: not enough left
    if (n < 1 || n > TICKETS) return 0;                     // 0, a negative and a huge number
    int seen = atomic_load(&sold);
    while (seen <= TICKETS - n)
        if (atomic_compare_exchange_weak(&sold, &seen, seen + n)) return 1;
    return 0;
}
static int take_blind(int n) {                              // add first, and take it back if it was too much
    if (n < 1 || n > TICKETS) return 0;
    if (atomic_fetch_add(&sold, n) + n <= TICKETS) return 1;
    atomic_fetch_sub(&sold, n);
    return 0;
}
static void *buyer(void *unused) {
    for (int i = 0; i < WISHES; i++) {
        if (blind ? take_blind(1) : take(1)) atomic_fetch_add(&handed_out, 1);
        int now = atomic_load(&sold), top = atomic_load(&highest);
        while (now > top && !atomic_compare_exchange_weak(&highest, &top, now)) { }
    }
    return unused;
}
int main(int argc, char **argv) {
    if (argc != 2 || (strcmp(argv[1], "loop") && strcmp(argv[1], "blind"))) { puts("Choose one: loop or blind"); return 1; }
    blind = !strcmp(argv[1], "blind");
    assert(!take(0) && !take(-5) && !take(101) && !take_blind(0) && !take_blind(-5) && !take_blind(101));
    pthread_t t[BUYERS];
    for (int i = 0; i < BUYERS; i++) pthread_create(&t[i], NULL, buyer, NULL);
    for (int i = 0; i < BUYERS; i++) pthread_join(t[i], NULL);
    assert(handed_out == TICKETS && sold == TICKETS);
    if (!blind) assert(highest == TICKETS);
    printf("%d wishes, %d tickets handed out. ", BUYERS * WISHES, handed_out);
    puts(blind ? "On the way the counter can show more than 100" : "The counter never showed more than 100");
}
