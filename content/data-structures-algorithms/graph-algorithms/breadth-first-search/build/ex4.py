"""Exercise 4: ten searches in one pass. Bit i of a number says: the news of person i has arrived here."""
from step1 import graph, search


def all_at_once(graph):
    names = list(graph)
    known = {name: 1 << i for i, name in enumerate(names)}
    fresh, total, pairs, ring, checks = dict(known), 0, 0, 0, 0
    while any(fresh.values()):
        ring += 1
        arrived = dict.fromkeys(names, 0)
        for person in names:
            if fresh[person]:
                for friend in graph[person]:
                    checks += 1
                    arrived[friend] |= fresh[person]     # up to ten pieces of news in one step
        for name in names:
            fresh[name] = arrived[name] & ~known[name]
            known[name] |= fresh[name]
            pairs += bin(fresh[name]).count("1")
            total += ring * bin(fresh[name]).count("1")
    return total, pairs, checks


total, pairs, checks = all_at_once(graph)
print(f"{pairs} pairs, {total / pairs:.2f} calls apart on average, {checks} checks instead of {10 * 30}")
assert total == sum(sum(search(graph, person).values()) for person in graph)
