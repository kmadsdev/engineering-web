"""Step 3: a larger town, numbers instead of names, one list per ring."""
import random
import sys


def make_town(people, friends, seed=1):
    """Random friendships, about `friends` for each person."""
    rng, lists = random.Random(seed), [set() for _ in range(people)]
    for _ in range(people * friends // 2):
        a, b = rng.randrange(people), rng.randrange(people)
        if a != b:
            lists[a].add(b)
            lists[b].add(a)
    return [sorted(one) for one in lists]


def search(town, start):
    ring_of = [-1] * len(town)           # -1: hasn't heard it
    ring_of[start] = 0
    ring, report = [start], []
    while ring:
        following, calls = [], 0
        for person in ring:
            for friend in town[person]:
                calls += 1
                if ring_of[friend] < 0:
                    ring_of[friend] = ring_of[person] + 1
                    following.append(friend)
        report.append((len(ring), calls))
        ring = following                 # the next ring takes over
    return ring_of, report


if __name__ == "__main__":
    words = sys.argv[1:] or ["20000", "16"]
    if len(words) != 2 or not all(w.isascii() and w.isdigit() and 1 <= int(w) <= most for w, most in zip(words, (100_000, 100))):
        sys.exit("usage: python3 step3.py PEOPLE FRIENDS, up to 100000 people with up to 100 friends")
    town = make_town(*map(int, words))
    ring_of, report = search(town, 0)
    print("ring  people    calls  first calls")
    for number, (people, calls) in enumerate(report):
        new = report[number + 1][0] if number + 1 < len(report) else 0
        print(f"{number:4} {people:7,} {calls:8,}  {100 * new / max(calls, 1):9.1f} %")
    print(f"{sum(p for p, _ in report):,} of {len(town):,} people, {sum(c for _, c in report):,} calls")
