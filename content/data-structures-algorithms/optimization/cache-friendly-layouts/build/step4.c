/* Step 4: a chain of 20,000 pupils in one array. The link is a number of a slot and not an address */
#include "desk.h"
enum { N = 20000, NONE = -1 };
typedef struct { int32_t pupil, next; } Node;
typedef struct { int32_t slot; uint32_t turn; } Ticket;      /* turn: how often the slot had been emptied */
static Node *node;
static uint32_t *turn_of;

static long walk(int32_t first) {
    long s = 0;
    for (int32_t i = first; i != NONE; i = node[i].next) { look(&node[i], sizeof *node); s = s * 31 % 1000003 + node[i].pupil; }
    return s;
}
static Node *open_ticket(Ticket t) { return t.slot >= 0 && t.slot < N && turn_of[t.slot] == t.turn ? &node[t.slot] : NULL; }

int main(void) {
    node = room(N * sizeof *node); turn_of = room(N * sizeof *turn_of);
    int32_t first = 0;
    for (int32_t k = 0, slot = 0; k < N; k++) {              /* pupil k lies in slot k * 7919 mod N: criss-cross */
        int32_t after = (slot + 7919) % N;
        node[slot] = (Node){k, k == N - 1 ? NONE : after};
        slot = after;
    }
    clear_desk(); long a = walk(first);
    printf("criss-cross: %6ld lines, %6ld of them could be guessed\n", trips, guessed);

    Node *tidy = room(N * sizeof *tidy);                     /* copy in the order of the chain: the links become 1, 2, 3 ... */
    int32_t k = 0;
    for (int32_t i = first; i != NONE; i = node[i].next, k++) tidy[k] = (Node){node[i].pupil, node[i].next == NONE ? NONE : k + 1};
    node = tidy; first = 0;
    for (int32_t i = 0; i < N; i++) turn_of[i]++;            /* everything moved: each old ticket is void */
    clear_desk(); long b = walk(first);
    printf("tidied:      %6ld lines, %6ld of them could be guessed, %s chain\n\n", trips, guessed, a == b ? "the same" : "ANOTHER");

    Ticket emma = {5, turn_of[5]};
    printf("slot 5, Emma's ticket:    %s\n", open_ticket(emma) ? "open" : "refused");
    turn_of[5]++;                                            /* she leaves the school, somebody else gets slot 5 */
    Ticket noah = {5, turn_of[5]};
    printf("after she left, hers:     %s\n", open_ticket(emma) ? "open" : "refused");
    printf("slot 5, Noah's ticket:    %s\n", open_ticket(noah) ? "open" : "refused");
}
