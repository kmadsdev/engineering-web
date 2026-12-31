# Exercise 4: the comparison of the two books on Sunday. Ours: number -> (amount, state, days old). Theirs: number -> amount.
MEMORY = 7                                   # older requests aren't carried out by the bank any more
ours = {17: (100, "open", 2), 18: (40, "receipt", 5), 19: (60, "open", 1), 20: (25, "receipt", 3),
        21: (80, "receipt", 4), 23: (70, "refused", 6), 24: (30, "open", 9)}
theirs = {17: 100, 18: 40, 21: 90, 22: 15, 23: 70}

def compare(ours, theirs):
    for number in sorted(ours.keys() | theirs.keys()):
        amount, state, days = ours.get(number, (None, "no line", 0))
        booked = theirs.get(number)
        if state == "no line":
            yield number, "they have it, we never noted it: call them"
        elif state == "refused":
            if booked is not None:
                yield number, "we say refused, they booked it: call them"
        elif booked is None:
            if state != "open":
                yield number, "our receipt, but no line there: call them"
            elif days > MEMORY:
                yield number, "never done, and too old to come: decide"
            else:
                yield number, f"not there yet: cancel {number}, then decide"
        elif booked != amount:
            yield number, f"we say {amount}, they say {booked}: call them"
        elif state == "open":
            yield number, "it was done: close the line"

for number, what in compare(ours, theirs):
    print(number, what)
