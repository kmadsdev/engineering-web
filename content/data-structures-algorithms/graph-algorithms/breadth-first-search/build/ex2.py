"""Exercise 2: numbers that only one side has. Telling reads who I call, asking reads who calls me."""
from step1 import search


def turn_round(calls):
    callers = {person: [] for person in calls}
    for person, friends in calls.items():
        for friend in friends:
            callers[friend].append(person)
    return callers


def ask(lists, start):
    ring, number, new = {start: 0}, 0, [start]
    while new:
        new = [p for p in lists if p not in ring and any(ring.get(f) == number for f in lists[p])]
        number += 1
        ring.update((p, number) for p in new)
    return ring


calls = {"Ada": ["Ben"], "Ben": ["Cleo"], "Cleo": [], "Dan": ["Ada"]}      # Dan has Ada's number, nobody has Dan's
print("telling           ", search(calls, "Ada"))
print("asking, same lists", ask(calls, "Ada"))
print("asking, turned    ", ask(turn_round(calls), "Ada"))
assert ask(turn_round(calls), "Ada") == search(calls, "Ada")
