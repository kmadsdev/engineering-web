# Step 3: a program that reads the machine and looks for mistakes in it.
import sys
from collections import Counter
from step2 import EVENTS, STATES, answer, load

ENDS = {"delivered", "canceled"}
OURS = {"timeout", "pack", "hand_over"}          # the shop can send these itself. That it really does is another question

# Typed by hand from the drawing, not made from order.txt: a number is the next state, a dot is no arrow.
DRAWN = """2...7....
.311.....
....74...
....7.5..
.......67
.........
........."""

def reach(starts, steps):
    """Every state that can be reached from the starts over these steps."""
    seen, todo = set(starts), list(starts)
    while todo:
        here = todo.pop()
        for a, b in steps:
            if a == here and b not in seen:
                seen.add(b); todo.append(b)
    return seen

def check(rows, start="placed", ends=ENDS):
    found, names = [], {start} | set(ends) | {s for a, _, b in rows for s in (a, b)}
    steps = [(a, b) for a, _, b in rows]
    for (a, event), n in Counter((a, e) for a, e, _ in rows).items():
        if n > 1: found.append(f"{n} arrows for '{event}' in {a}")
    can_start, can_end = reach([start], steps), reach(ends, [(b, a) for a, b in steps])
    found += [f"no way leads to {s}" for s in sorted(names - can_start)]
    found += [f"no way leads from {s} to an end" for s in sorted(names - can_end)]
    found += [f"'{event}' leads out of the end {a}" for a, event, _ in rows if a in ends]
    return found

def waits(rows, ends=ENDS):
    """States that only somebody else can end: the customer, the bank or the courier."""
    out = {}
    for a, event, _ in rows: out.setdefault(a, set()).add(event)
    return [f"{a} waits for others only: {', '.join(sorted(e))}" for a, e in out.items() if a not in ends and not e & OURS]

def walk():
    """All pairs through the program, held against the drawing. Returns how often each answer came."""
    count = Counter()
    for state, line in zip(STATES, DRAWN.split("\n")):
        for event, sign in zip(EVENTS, line):
            after, words = answer(state, event)
            assert (words == "done") == (sign != "."), (state, event)
            assert after == (state if sign == "." else STATES[int(sign) - 1]), (state, event)
            count[words] += 1
    return count

PLANTED = {
    "a word mistyped":     lambda r: [("paid", "pack", "paked") if x[1] == "pack" else x for x in r],
    "a room without door": lambda r: r + [("paid", "hold", "on_hold")],
    "two that go round":   lambda r: r + [("paid", "hold", "on_hold"), ("on_hold", "ask", "asked"), ("asked", "hold", "on_hold")],
    "two for one event":   lambda r: r + [("packed", "cancel", "paid")],
    "an end with an exit": lambda r: r + [("delivered", "returned", "canceled")],
}

if __name__ == "__main__":
    rows, what = load(), sys.argv[1] if len(sys.argv) > 1 else "walk"
    if what == "walk":
        count = walk()
        print(f"{len(STATES)} states x {len(EVENTS)} events = {sum(count.values())} pairs:", "; ".join(f"{n} {words}" for words, n in count.most_common()))
        print("findings:", check(rows) or "none")
    elif what == "break":
        for name, change in PLANTED.items():
            findings = check(change(rows))
            assert findings, name
            print(f"{name:21}{'; '.join(findings)}")
    elif what == "waits":
        print("\n".join(waits(rows)))
    elif what == "mermaid":
        print("stateDiagram-v2\n    [*] --> placed")
        for a, event, b in rows: print(f"    {a} --> {b}: {event}")
        for end in sorted(ENDS): print(f"    {end} --> [*]")
    else: sys.exit("say walk, break, waits or mermaid")
