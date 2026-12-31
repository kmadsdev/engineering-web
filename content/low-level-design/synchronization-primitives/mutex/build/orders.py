"""Goes through every order in which the steps of two or three guests can happen. Run: python3 orders.py [sign|mutex|nolook|one|peek]"""
import sys
from functools import lru_cache

NAMES = ("Rahel", "Timur", "Cosmin")

def moves(kind, state):
    """All next states: what one guest does in one step that nobody can interrupt."""
    word, guests = state
    for i, (at, left) in enumerate(guests):
        def go(new_word, new_at, left=left, others=guests):
            after = list(others); after[i] = (new_at, left)
            return new_word, tuple(after)
        who = NAMES[i]
        if at == "outside" and left:
            if kind == "sign": yield f"{who} reads {word}", go(word, "saw free") if word == 0 else state
            elif word == 0:    yield f"{who}: 0 -> 1, has the key", go(1, "inside")
            else:              yield f"{who} sees {word}, not free", go(word, "marks")
        elif at == "saw free": yield f"{who} writes 1, goes in", go(1, "inside")
        elif at == "marks":
            if word == 0:      yield f"{who}: 0 -> 2, has the key", go(2, "inside")
            else:              yield f"{who}: {word} -> 2, goes down", go(2, "stairs")
        elif at == "stairs":
            if word == 2 or kind == "nolook": yield f"{who} falls asleep, the word is {word}", go(word, "asleep")
            else:              yield f"{who} is sent up again, the word is {word}", go(word, "marks")
        elif at == "inside" and kind == "sign": yield f"{who} writes 0, goes home", go(0, "outside", left - 1)
        elif at == "inside" and kind == "peek": yield f"{who} reads {word}", go(word, f"read {word}")
        elif at in ("inside", "read 1", "read 2"):
            seen = word if at == "inside" else int(at[-1])
            yield f"{who}: {word} -> 0", go(0, "calls" if seen == 2 else "outside", left - (seen != 2))
        elif at == "calls":
            home = go(word, "outside", left - 1)[1]
            sleepers = [j for j, (other, _) in enumerate(home) if other == "asleep"]
            if not sleepers: yield f"{who} calls, nobody sleeps", (word, home)
            for j in sleepers:                               # the porter may wake any of them
                woken = list(home); woken[j] = ("outside" if kind == "one" else "marks", home[j][1])
                yield f"{who} calls, {NAMES[j]} wakes up", (word, tuple(woken))

def verdict(state):
    inside = sum(at in ("inside", "read 1", "read 2") for at, _ in state[1])
    return "two inside" if inside > 1 else None

def search(kind, people, rounds):
    start = (0, tuple(("outside", rounds) for _ in range(people)))
    how, line, bad = {start: None}, [start], None
    for state in line:                                       # nearest first, so the first bad order is a shortest one
        following = [(what, after) for what, after in moves(kind, state) if after != state]
        problem = verdict(state)
        if not following and any(left for _, left in state[1]): problem = "sleeps for ever"
        if problem and not bad: bad = (problem, state)
        for what, after in following:
            if after not in how: how[after] = (what, state); line.append(after)
    if not bad:
        @lru_cache(None)
        def orders(state): return sum(orders(after) for _, after in moves(kind, state)) or 1
        return len(how), orders(start), None, []
    story, state = [], bad[1]
    while how[state]: what, state = how[state]; story.append(what)
    return len(how), None, bad[0], story[::-1]

if __name__ == "__main__":
    kinds = sys.argv[1:] or ["mutex"]
    if set(kinds) - {"sign", "mutex", "nolook", "one", "peek"}: sys.exit("Choose from: sign mutex nolook one peek")
    for kind in kinds:
        for people, rounds in ((2, 1), (2, 2), (3, 1), (3, 2)):
            states, orders, problem, story = search(kind, people, rounds)
            print(f"{kind}, {people} guests, {rounds} shower{'s' if rounds > 1 else ' '} each: ", end="")
            if not problem: print(f"{orders:,} orders, {states:,} states, never two inside, nobody sleeps for ever"); continue
            print(problem + ", after")
            for number, what in enumerate(story, 1): print(f"  {number:2}  {what}")
            break
