# Walks through every state that some transfers can reach. Run: python3 step2.py
from collections import deque
from itertools import permutations, product

NAMES = ["Yusra", "Stellan", "Wren"]

def as_written(source, target):
    return [("takes", source), ("takes", target), ("gives back", target), ("gives back", source)]

def by_number(source, target):
    return as_written(*sorted([source, target]))

def held(plan, done):                        # the locks in one hand after its first steps
    hand = set()
    for verb, lock in plan[:done]:
        hand.add(lock) if verb == "takes" else hand.remove(lock)
    return hand

def explore(plans):
    """Returns the shortest way into a state in which nobody can go on (or None), and the number of states."""
    start = (0,) * len(plans)                # a state: how many steps each thread has done
    came, line = {start: None}, deque([start])
    while line:
        state = line.popleft()
        taken = set().union(*(held(plan, done) for plan, done in zip(plans, state)))
        left = [who for who, plan in enumerate(plans) if state[who] < len(plan)]
        free = [who for who in left if plans[who][state[who]][0] != "takes" or plans[who][state[who]][1] not in taken]
        if left and not free:                # somebody isn't done, and nobody can take a step
            way = []
            while came[state]:
                state, who = came[state]
                way.append(f"{NAMES[who]} {' '.join(map(str, plans[who][state[who]]))}")
            return way[::-1], len(came)
        for who in free:
            after = state[:who] + (state[who] + 1,) + state[who + 1:]
            if after not in came:
                came[after] = (state, who)
                line.append(after)
    return None, len(came)

if __name__ == "__main__":
    way, _ = explore([as_written(17, 42), as_written(42, 17)])
    print("as written, the shortest way into the circle:", ", then ".join(way))
    transfers = list(permutations([17, 42, 58, 99], 2))         # all 12 transfers between four accounts
    for threads in (2, 3):
        for plan in (as_written, by_number):
            cases = list(product(transfers, repeat=threads))
            stuck = sum(explore([plan(*t) for t in case])[0] is not None for case in cases)
            print(f"{threads} threads, {plan.__name__:10} {len(cases):5} combinations, {stuck:4} can get stuck")
            assert plan is as_written or stuck == 0
