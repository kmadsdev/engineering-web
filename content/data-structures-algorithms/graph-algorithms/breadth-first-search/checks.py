"""Every small graph, every start: do the programs of build/ agree with a plain one that tries all ways?"""
import random
import sys
from math import comb
from collections import deque
from itertools import combinations, permutations
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "build"))
import step1, step2, step3, step4, step5
import importlib.util
spec = importlib.util.spec_from_file_location("break_it", Path(__file__).parent / "build" / "break.py")
break_it = importlib.util.module_from_spec(spec)
spec.loader.exec_module(break_it)


def all_ways(graph, start):
    """No queue: walk every way that visits nobody twice, keep the shortest length to each vertex."""
    best = {}
    def walk(vertex, seen):
        if len(seen) - 1 < best.get(vertex, 99):
            best[vertex] = len(seen) - 1
        for other in graph[vertex]:
            if other not in seen:
                walk(other, seen | {other})
    walk(start, frozenset([start]))
    return best


def overwritten(graph, start):
    """Marked late, and the ring number written at every call: the mistake with a wrong answer."""
    ring, done, queue = {start: 0}, set(), deque([start])
    while queue:
        person = queue.popleft()
        if person in done:
            continue
        done.add(person)
        for friend in graph[person]:
            if friend not in done:
                ring[friend] = ring[person] + 1
                queue.append(friend)
    return ring


def ask_whoever_knows(graph, start):
    """Asking, but a yes also counts from somebody who heard it in this very round."""
    ring, number = {start: 0}, 0
    while True:
        new = 0
        for person in range(len(graph)):
            if person not in ring and any(friend in ring for friend in graph[person]):
                ring[person], new = number + 1, new + 1
        if not new:
            return ring
        number += 1


def one_by_one(graph, start, goal):
    """From both ends, but one person at a time instead of whole rings, and stop at the first touch."""
    if start == goal:
        return 0
    ring, queue, side = [{start: 0}, {goal: 0}], [deque([start]), deque([goal])], 0
    while queue[0] and queue[1]:
        person = queue[side].popleft()
        for friend in graph[person]:
            if friend in ring[1 - side]:
                return ring[side][person] + 1 + ring[1 - side][friend]
            if friend not in ring[side]:
                ring[side][friend] = ring[side][person] + 1
                queue[side].append(friend)
        side = 1 - side
    return None


def check(graph, undirected):
    global starts, wrong_overwritten, wrong_ask
    for start in range(len(graph)):
        starts += 1
        truth = all_ways(graph, start)
        assert step1.search(graph, start) == truth
        parent = step2.search(graph, start)
        assert {v: len(step2.way(parent, v)) - 1 for v in parent} == truth
        assert all(p is None or v in graph[p] for v, p in parent.items())
        full = [truth.get(v, -1) for v in range(len(graph))]
        assert step3.search(graph, start)[0] == full
        for slow in (break_it.late, break_it.late_and_blind):
            assert slow(graph, start)[0] == truth
        wrong_overwritten += overwritten(graph, start) != truth
        if undirected:                                 # asking and meeting read the lists backwards
            assert step4.search(graph, start)[0] == full
            wrong_ask += ask_whoever_knows(graph, start) != truth
            for goal in range(len(graph)):
                found = step5.meet(graph, start, goal)[0]
                assert (None if found is None else len(found) - 1) == truth.get(goal)


for side in range(1, 9):                               # one slip per shortest way: a yard has comb(2 * side, side) - 1 in all
    yard = break_it.yard(side)
    assert break_it.late_and_blind(yard, (0, 0))[1] == comb(2 * side, side) - 1
    assert break_it.late(yard, (0, 0))[1] == sum(map(len, yard.values())) // 2 + 1
starts = wrong_overwritten = wrong_ask = graphs = 0
for size in range(1, 6):
    pairs = list(combinations(range(size), 2))
    for bits in range(2 ** len(pairs)):
        graph = [[] for _ in range(size)]
        for i, (a, b) in enumerate(pairs):
            if bits >> i & 1:
                graph[a].append(b)
                graph[b].append(a)
        check(graph, True)
        graphs += 1
print(f"undirected, 1 to 5 vertices: {graphs:,} graphs, {starts:,} starts, all distances right")
print(f"  ring number overwritten: {wrong_overwritten:,} starts wrong; asking somebody who has only just heard it: {wrong_ask:,} wrong")
starts = wrong_overwritten = graphs = 0
for size in range(1, 5):
    pairs = list(permutations(range(size), 2))
    for bits in range(2 ** len(pairs)):
        graph = [[] for _ in range(size)]
        for i, (a, b) in enumerate(pairs):
            if bits >> i & 1:
                graph[a].append(b)
        check(graph, False)
        graphs += 1
print(f"directed, 1 to 4 vertices: {graphs:,} graphs, {starts:,} starts, all distances right")
rng, wrong, joined = random.Random(47), 0, 0
for _ in range(20_000):
    size = rng.randrange(2, 40)
    town = step3.make_town(size, rng.randrange(1, 6), rng.randrange(10 ** 9))
    start, goal = rng.randrange(size), rng.randrange(size)
    truth = step1.search(town, start).get(goal)
    found = step5.meet(town, start, goal)[0]
    assert (None if found is None else len(found) - 1) == truth
    assert step4.search(town, start)[0] == step3.search(town, start)[0]
    if truth is not None:
        joined += 1
        wrong += one_by_one(town, start, goal) != truth
print(f"20,000 random graphs, {joined:,} pairs with a way: whole rings always right, one person at a time wrong {wrong:,} times")
places = break_it.yard(100)                            # Sibel's rule where rings are small
number = {place: i for i, place in enumerate(places)}
report = step4.search([[number[q] for q in places[p]] for p in places], 0)[1]
asked = [how for _, how, _, _ in report].count("ask")
assert all(how == "ask" for _, how, _, _ in report[-asked:])
print(f"yard, 100 x 100: {sum(r[2] for r in report):,} calls instead of {sum(r[3] for r in report):,}, asking in the last {asked} of {len(report)} rounds")
