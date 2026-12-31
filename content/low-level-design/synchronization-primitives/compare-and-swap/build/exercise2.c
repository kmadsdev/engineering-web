// Exercise 2: the record and its holder in one word. The score lies in the upper half, so the larger word is the better record.
#include <assert.h>
#include <pthread.h>
#include <stdatomic.h>
#include <stdint.h>
#include <stdio.h>

static _Atomic uint64_t board;
static uint64_t pack(uint32_t score, uint32_t who) { return (uint64_t)score << 32 | who; }

static int write_up(uint32_t score, uint32_t who) {
    uint64_t seen = atomic_load(&board);
    while (score > (uint32_t)(seen >> 32))                       // only a higher score counts, never a higher name
        if (atomic_compare_exchange_weak(&board, &seen, pack(score, who))) return 1;
    return 0;
}
static void *player(void *number) {                              // each score belongs to exactly one player: score % 4
    uint32_t who = (uint32_t)(uintptr_t)number;
    for (uint32_t score = who; score < 400000; score += 4) {
        write_up(score, who);
        uint64_t now = atomic_load(&board);
        assert((now >> 32) % 4 == (uint32_t)now);                // never one player's score with another one's name
    }
    return NULL;
}
int main(void) {
    pthread_t t[4];
    for (uintptr_t i = 0; i < 4; i++) pthread_create(&t[i], NULL, player, (void *)i);
    for (int i = 0; i < 4; i++) pthread_join(t[i], NULL);
    uint64_t end = atomic_load(&board);
    printf("record %u by player %u. The word is 0x%016llx\n", (unsigned)(end >> 32), (unsigned)end, (unsigned long long)end);
    assert(!write_up(399999, 7) && !write_up(0, 3) && write_up(UINT32_MAX, 1));
}
