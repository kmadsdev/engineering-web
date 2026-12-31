# Tibor changes a card and leaves it hanging. Run: python3 break_change.py, then: python3 break_change.py many
import random, sys
from step1 import push, pop
from step2 import broken_at

def yard():
    heap = [[20, "yellow"], [50, "orange"], [35, "brown"], [245, "blue"], [75, "violet"], [160, "red"], [45, "gray"]]
    next(card for card in heap if card[1] == "blue")[0] = 40    # changed in place: no swap, no error
    print("the rule breaks at place", broken_at(heap))
    clock = 0
    while heap:
        time, name = pop(heap)
        clock = max(clock, time)                                # nobody can take a pot out in the past
        print(f"{name:7} wanted {time:3}, comes at {clock:3}" + (f"   {clock - time} LATE" if clock > time else ""))

def many():
    rng, late, exact = random.Random(22), [], 0
    for _ in range(2000):
        heap = []
        for i in range(1000):                                   # 1,000 timers, spread over a day of 86,400 s
            push(heap, [rng.randrange(86_400), i])
        i = at = rng.randrange(1000)
        card, above, clock = heap[at], 5, 0
        while i:                                                # the latest entry on the way to the top
            i = (i - 1) // 2
            above = max(above, heap[i][0])
        card[0] = 5                                             # one of them shall now fire after 5 s
        while True:
            now = pop(heap)
            clock = max(clock, now[0])
            if now is card:
                break
        assert clock <= above
        late.append(clock - 5)
        exact += clock == above
    late.sort()
    print(f"2,000 trials: on time {sum(x == 0 for x in late)}, half of them more than {late[1000] / 3600:.1f} h late, "
          f"one in ten more than {late[1800] / 3600:.1f} h, the worst {late[-1] / 3600:.1f} h")
    print(f"exactly as late as the latest entry above it: {exact:,} of 2,000, earlier: {2000 - exact}")

if __name__ == "__main__":
    if sys.argv[1:] in ([], ["many"]):
        many() if sys.argv[1:] else yard()
    else:
        sys.exit("usage: python3 break_change.py [many]")
