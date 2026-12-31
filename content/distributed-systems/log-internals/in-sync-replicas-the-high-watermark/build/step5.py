# Step 5: each line carries the number of its first clerk's shift. Whoever joins asks where that shift ended in the leader's book.
from step1 import Clerk
from step4 import copy_all, join

class Dated(Clerk):
    def __init__(self, name, lines):                  # lines = [(shift, text), ...]
        super().__init__(name)
        self.book = list(lines)
    def end_of(self, shift):
        """The last shift in this book up to the one asked for, and the line after its last line."""
        lines = [(s, n) for n, (s, _) in enumerate(self.book) if s <= shift]
        return (max(s for s, _ in lines), lines[-1][1] + 1) if lines else (None, 0)

def by_shift(clerk, leader):
    keep = clerk.end()
    while keep:
        mine = clerk.book[keep - 1][0]                # "my last line is from shift 7"
        shift, end = leader.end_of(mine)              # "shift 7 ended before line 105"
        if shift == mine:
            return min(keep, end)
        keep = clerk.end_of(shift)[1] if shift else 0 # the leader never had that shift: go back to one that we share
        keep = min(keep, end)
    return 0

def books(ragnar, thora):
    old = [(7, "doors open")] + [(7, f"lot {n}") for n in range(1, 104)]
    return Dated("Ragnar", old + ragnar), Dated("Thora", old + thora)

BASIL, ORLA = (7, "lot 104, herring, Basil"), (7, "lot 105, cod, Orla")

def play(name):
    if name == "walk":                                # Thora comes back, Ragnar still leads
        ragnar, thora = books([BASIL], [BASIL])
        return join(thora, ragnar, by_shift), thora, ragnar
    if name == "split":                               # Ragnar comes back, Thora leads and has sold 104 again
        ragnar, thora = books([BASIL], [(8, "lot 104, herring, a stranger"), (8, "lot 105, cod, Orla")])
    if name == "faint":                               # Ragnar comes back with a line that nobody else has
        ragnar, thora = books([BASIL, ORLA], [BASIL, (8, "lot 105, cod, a stranger"), (8, "lot 106"), (8, "lot 107")])
    struck = join(ragnar, thora, by_shift)
    copy_all(ragnar, thora)
    return struck, ragnar, thora

if __name__ == "__main__":
    for name in ("walk", "split", "faint"):
        struck, clerk, leader = play(name)
        assert clerk.book == leader.book              # the promise: afterwards both books are the same
        print(f"{name:<6}{clerk.name} strikes {[text for _, text in struck] or 'nothing'}, both books end at {clerk.end() - 1}")
