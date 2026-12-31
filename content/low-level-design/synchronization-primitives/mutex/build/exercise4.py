"""Exercise 4: always call the porter, and hang the key back afterwards. Run: python3 exercise4.py"""
import orders

normal = orders.moves
def moves(kind, state):
    word, guests = state
    def after(i, new_word, at, left, woken=None):
        line = list(guests); line[i] = (at, left)
        if woken is not None: line[woken] = ("marks", guests[woken][1])
        return new_word, tuple(line)
    for i, (at, left) in enumerate(guests):
        if at == "inside":                                  # still has the key, and calls already
            sleepers = [j for j, (where, _) in enumerate(guests) if where == "asleep"]
            if not sleepers: yield f"{orders.NAMES[i]} calls, nobody sleeps", after(i, word, "calls", left)
            for j in sleepers: yield f"{orders.NAMES[i]} calls, {orders.NAMES[j]} wakes up", after(i, word, "calls", left, j)
        elif at == "calls": yield f"{orders.NAMES[i]}: {word} -> 0", after(i, 0, "outside", left - 1)
        else:
            alone = (word, tuple(g if j == i else ("outside", 0) if g[0] != "asleep" else g for j, g in enumerate(guests)))
            for what, new in normal(kind, alone): yield what, after(i, new[0], *new[1][i])

orders.moves = moves
problem, story = orders.search("mutex", 2, 1)[2:]
print("call first, then hang it back:", problem)
for number, what in enumerate(story, 1): print(f"  {number:2}  {what}")
