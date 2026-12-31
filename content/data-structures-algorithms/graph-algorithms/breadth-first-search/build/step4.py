"""Step 4: when most people know it, those who don't ask."""
from step1 import graph
from step3 import make_town


def search(town, start):
    ring_of = [-1] * len(town)
    ring_of[start] = 0
    ring, number, report = [start], 0, []
    open_calls = sum(map(len, town)) - len(town[start])    # on the lists of those who don't know
    while ring:
        ring_calls = sum(len(town[person]) for person in ring)
        following, calls = [], 0
        ask = ring_calls > open_calls    # telling would take more calls than asking ever can
        if ask:
            for person in range(len(town)):
                if ring_of[person] < 0:
                    for friend in town[person]:
                        calls += 1
                        if ring_of[friend] == number:      # knew it when the round began
                            ring_of[person] = number + 1
                            following.append(person)
                            break                          # one yes is enough
        else:
            for person in ring:
                for friend in town[person]:
                    calls += 1
                    if ring_of[friend] < 0:
                        ring_of[friend] = number + 1
                        following.append(friend)
        report.append((len(ring), "ask" if ask else "tell", calls, ring_calls))
        open_calls -= sum(len(town[person]) for person in following)
        ring, number = following, number + 1
    return ring_of, report


def show(title, town):
    print(title)
    _, report = search(town, 0)
    for number, (people, how, calls, told) in enumerate(report):
        print(f"  ring {number}: {people:6,} people {how:>4} {calls:8,} calls (telling: {told:7,})")
    print(f"  in all {sum(r[2] for r in report):,} calls instead of {sum(r[3] for r in report):,}")


if __name__ == "__main__":
    names = list(graph)
    show("ten families", [[names.index(f) for f in graph[n]] for n in names])
    show("20,000 people", make_town(20_000, 16))
