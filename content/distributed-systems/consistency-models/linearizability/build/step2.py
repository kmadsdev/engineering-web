# Step 2: the same question for longer histories, without trying the same thing twice.
from collections import namedtuple

Op = namedtuple("Op", "who start end what value")    # value of a cas: (old, new)
NEVER = float("inf")                                 # end of an operation that got no answer


def step(sign, op):
    """What one single sign shows after op, or None if op can't happen now."""
    if op.what == "write":
        return op.value
    if op.what == "read":
        return sign if op.value == sign else None
    old, new = op.value                              # cas: compare and set
    return new if sign == old else None


def check(history, sign="open", memory=True):
    """Returns (an order or None, the longest order that worked, states looked at)."""
    ops = sorted(history, key=lambda op: op.start)
    seen, looked, longest = set(), 0, []
    stack = [(sign, frozenset(range(len(ops))), [])]
    while stack:
        sign, left, order = stack.pop()
        if memory:
            if (sign, left) in seen:
                continue
            seen.add((sign, left))
        looked += 1
        if len(order) > len(longest):
            longest = order
        if all(ops[i].end == NEVER for i in left):   # only unanswered ones are left
            return order, order, looked
        first_end = min(ops[i].end for i in left)
        for i in sorted(left, reverse=True):
            if ops[i].start <= first_end:            # nobody in `left` was finished before it
                after = step(sign, ops[i])
                if after is not None:
                    stack.append((after, left - {i}, order + [ops[i]]))
    return None, longest, looked


def smallest(history, sign="open"):
    """Leave out what isn't needed for the contradiction."""
    history = list(history)
    for op in list(history):
        rest = [o for o in history if o != op]
        written = {sign} | {o.value for o in rest if o.what == "write"} \
                        | {o.value[1] for o in rest if o.what == "cas"}
        read = {o.value for o in rest if o.what == "read"} \
             | {o.value[0] for o in rest if o.what == "cas"}
        if read <= written and check(rest, sign)[0] is None:
            history = rest
    return history


def show(history):
    for op in sorted(history, key=lambda op: op.start):
        end = "  ..." if op.end == NEVER else f"{op.end:5.1f}"
        value = "%s -> %s" % op.value if op.what == "cas" else op.value
        print(f"  {op.who:6}{op.start:5.1f} to {end}  {op.what:6}{value}")


SIX = [Op("Reto", 0, 6, "write", "closed"), Op("Carla", 1, 3, "read", "open"),
       Op("Yann", 2, 8, "read", "closed"),  Op("Selma", 7, 12, "write", "open"),
       Op("Carla", 9, 11, "read", "open"),  Op("Yann", 10, 14, "read", "closed")]
LOST = [Op("Reto", 0, NEVER, "write", "closed"), Op("Carla", 5, 6, "read", "open"),
        Op("Yann", 30, 31, "read", "closed")]

if __name__ == "__main__":
    for name, history in (("Six operations", SIX), ("Reto never got an answer", LOST),
                          ("The same, and Carla looks again", LOST + [Op("Carla", 40, 41, "read", "open")])):
        order, longest, looked = check(history)
        print(f"{name}: {looked} states")
        show(history)
        print("  one order that fits:" if order else "  NO ORDER FITS. This far it went:",
              " -> ".join(f"{op.who} {op.what}s {op.value}" for op in order or longest))
