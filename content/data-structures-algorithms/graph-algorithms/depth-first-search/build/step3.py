# The same walk with a rope of our own, and two short versions that aren't the same. python3 step3.py
from step1 import walk
from step2 import SHOP

def walk_rope(graph):
    came, left, clock = {}, {}, iter(range(1, 2 * len(graph) + 1))
    for start in graph:
        if start in came:
            continue
        came[start] = next(clock)
        rope = [(start, iter(graph[start]))]    # a vertex, and how far we are in its row
        while rope:
            u, row = rope[-1]                   # look at the last knot, don't untie it yet
            for v in row:                       # goes on where it stopped the last time
                if v not in came:
                    came[v] = next(clock)
                    rope.append((v, iter(graph[v])))
                    break
            else:                               # the row is at its end: leave
                left[u] = next(clock)
                rope.pop()
    return came, left

def push_all(graph, start, mark):
    order, pile = [], [start]
    seen = {start} if mark == "on the pile" else set()
    while pile:
        u = pile.pop()
        if mark == "when taken":
            if u in seen:
                continue                        # lay on the pile twice
            seen.add(u)
        order.append(u)
        for v in graph[u]:
            if v not in seen:
                pile.append(v)
                if mark == "on the pile":
                    seen.add(v)
    return order

if __name__ == "__main__":
    calls, rope = walk(SHOP, "app"), walk_rope(SHOP)
    print("module    came left")
    for u in SHOP:
        print(f"{u:9} {rope[0][u]:4} {rope[1][u]:4}")
    print("own rope and calls give the same numbers:", rope == calls)
    print("calls:                ", *calls[0])
    print("pile, marked if taken:", *push_all(SHOP, "app", "when taken"))
    small = {"A": ["B", "C", "D"], "B": [], "C": [], "D": ["B"]}
    print("four vertices, A -> B C D and D -> B")
    print("calls:                ", *walk(small, "A")[0])
    print("pile, marked if taken:", *push_all(small, "A", "when taken"))
    print("pile, marked if put:  ", *push_all(small, "A", "on the pile"))
