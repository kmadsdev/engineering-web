"""Five questions, one search. python3 uses.py yard | words | keys | schools | sides"""
import sys
from collections import defaultdict, deque
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "build"))
from step1 import graph

YARD = ["J..#....",
        ".#.#.##.",
        ".#...#..",
        ".####.#.",
        "......#S"]
LOCKED = ["a.@.A$"]                               # you stand at @, the key a opens the door A
WORDS = "cold cord card ward warm word worm gold bold bald ball wall wart cart core corn torn".split()


def search(starts, neighbors, done=lambda state: False):
    """The whole algorithm. A graph is just a function that names the neighbors."""
    parent, queue = {s: None for s in starts}, deque(starts)
    while queue:
        state = queue.popleft()
        if done(state):
            chain = []
            while state is not None:
                chain.append(state)
                state = parent[state]
            return chain[::-1], parent
        for other in neighbors(state):
            if other not in parent:
                parent[other] = state
                queue.append(other)
    return None, parent


def cells(plan, letter):
    return [(y, x) for y, row in enumerate(plan) for x, c in enumerate(row) if c == letter]


def beside(plan, place):
    y, x = place
    return [(b, a) for b, a in ((y - 1, x), (y, x + 1), (y + 1, x), (y, x - 1))
            if 0 <= b < len(plan) and 0 <= a < len(plan[0]) and plan[b][a] != "#"]


def yard():
    way, _ = search(cells(YARD, "J"), lambda p: beside(YARD, p), lambda p: YARD[p[0]][p[1]] == "S")
    for y, row in enumerate(YARD):
        print(" ".join("*" if (y, x) in way and c == "." else c for x, c in enumerate(row)))
    print(f"{len(way) - 1} steps, {sum(row.count('.') for row in YARD) + 2} open places")


def words():
    buckets = defaultdict(list)                       # c_rd: cord, card
    for word in WORDS:
        for i in range(len(word)):
            buckets[word[:i] + "_" + word[i + 1:]].append(word)
    near = lambda w: [o for i in range(len(w)) for o in buckets[w[:i] + "_" + w[i + 1:]] if o != w]
    way, _ = search(["cold"], near, lambda w: w == "warm")
    print(" -> ".join(way))
    print("bucket c_rd:", " ".join(buckets["c_rd"]))


def keys():
    def moves(state):                                 # a state is a place AND what you carry
        place, held = state
        for y, x in beside(LOCKED, place):
            c = LOCKED[y][x]
            if c.isupper() and c.lower() not in held:
                continue                              # a door without its key
            yield (y, x), held | {c} if c.islower() else held
    way, parent = search([(cells(LOCKED, "@")[0], frozenset())], moves, lambda s: LOCKED[s[0][0]][s[0][1]] == "$")
    print(f"{len(way) - 1} steps, {len(parent)} states seen\nthe way: " + " ".join(f"{y},{x}{'+a' if held else ''}" for (y, x), held in way))


def schools():
    near = {}
    for school in ("Bela", "Sibel"):                  # both start in the queue, each with its own name
        near[school] = school
    queue = deque(near)
    while queue:
        person = queue.popleft()
        for friend in graph[person]:
            if friend not in near:
                near[friend] = near[person]
                queue.append(friend)
    for school in ("Bela", "Sibel"):
        print(f"{school}: {' '.join(p for p in graph if near[p] == school)}")


def sides():
    ring, queue = {"Adebayo": 0}, deque(["Adebayo"])
    while queue:
        person = queue.popleft()
        for friend in graph[person]:
            if friend not in ring:
                ring[friend] = ring[person] + 1
                queue.append(friend)
            elif ring[friend] == ring[person]:
                return print(f"impossible: {person} and {friend} are friends, both in ring {ring[person]}")
    print("possible:", " ".join(p for p in ring if ring[p] % 2 == 0), "against the rest")


if __name__ == "__main__":
    uses = {"yard": yard, "words": words, "keys": keys, "schools": schools, "sides": sides}
    if len(sys.argv) != 2 or sys.argv[1] not in uses:
        sys.exit("usage: python3 uses.py " + " | ".join(uses))
    uses[sys.argv[1]]()
