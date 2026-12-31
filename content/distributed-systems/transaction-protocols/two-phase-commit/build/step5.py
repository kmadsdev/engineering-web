# Step 5: a register in three copies. The line counts when two of three have it, and a successor can
# finish T1 while C is still lying on the floor. Run: python3 step5.py
from itertools import product

class Copy:                                        # one of the three registers
    def __init__(self):
        self.up, self.promised, self.line = True, 0, None       # line: (number of the writer, word)

    def write(self, number, word):
        if not self.up or number < self.promised:
            return False                           # closed, or somebody newer has been here
        self.promised, self.line = number, (number, word)
        return True

    def visit(self, number):                       # "from now on I'm in charge. What stands here?"
        if not self.up or number <= self.promised:
            return None
        self.promised = number
        return [self.line]                         # a list, because the line may be missing

def decide(copies, number, word):                  # True if two of three have written it
    return sum(copy.write(number, word) for copy in copies) >= 2

def succeed(copies, number):                       # the successor: read two, repeat what stands there
    found = [seen[0] for seen in (copy.visit(number) for copy in copies) if seen]
    if len(found) < 2:
        return None                                # with one copy alone nobody may decide
    lines = [line for line in found if line]
    word = max(lines)[1] if lines else "abort"     # no line in two of three: C can't have finished
    return word if decide(copies, number, word) else None

def play(reached, closed, late, closed_later):
    """C's line reaches some copies, then C falls silent. One copy is closed while the first successor
    works, perhaps another one while a second successor does. If `late`, C was only slow, and goes on."""
    copies = [Copy() for _ in range(3)]
    said = "commit" if sum(copy.write(0, "commit") for copy, r in zip(copies, reached) if r) >= 2 else None
    if closed is not None:
        copies[closed].up = False
    word = succeed(copies, 1)
    for copy in copies:
        copy.up = True
    if late:                                       # C wakes up and writes to the rest
        wrote = [copy.write(0, "commit") for copy, r in zip(copies, reached) if not r]
        said = "commit" if sum(reached) + sum(wrote) >= 2 else said
    if closed_later is not None:
        copies[closed_later].up = False
    return said, word, succeed(copies, 2)

if __name__ == "__main__":
    print("copies with C's line  C told the shards  the successor says")
    for n in range(4):
        seen = {play([i < n for i in range(3)], closed, False, None)[:2] for closed in (None, 0, 1, 2)}
        print(f"{n:20}  {'commit' if n >= 2 else 'nothing':17}  {' or '.join(sorted({w for _, w in seen}))}")
    runs = [play(*r) for r in product(product((True, False), repeat=3), (None, 0, 1, 2), (False, True), (None, 0, 1, 2))]
    split = sum(len({w for w in run if w}) > 1 for run in runs)
    print(f"{len(runs)} orders tried. Two different words: {split}. No word at all: {sum(None in run[1:] for run in runs)}")
    assert split == 0
