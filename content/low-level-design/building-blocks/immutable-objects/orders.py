# All orders in which one reader and one writer can take their steps. Run: python3 orders.py
from itertools import combinations
from math import comb

def play(lines, writer_turns, sheets):
    """The reader reads `lines` lines. The writer writes as many, or makes a new sheet and moves the arrow."""
    old, new = ["old"] * lines, ["new"] * lines
    arrow, page, seen = old, None, []
    todo = 0
    for turn in range(2 * lines):
        if turn in writer_turns:
            if not sheets: old[todo] = "new"        # rubs out line after line
            elif todo == lines - 1: arrow = new     # one move at the end, the lines before are private
            todo += 1
        else:
            if page is None: page = arrow           # looks at the arrow once
            seen.append(page[len(seen)])
    return len(set(seen)) > 1                       # half old, half new

for lines in (2, 3, 6):
    turns = list(combinations(range(2 * lines), lines))
    assert len(turns) == comb(2 * lines, lines)
    pencil, ink = (sum(play(lines, set(t), sheets) for t in turns) for sheets in (False, True))
    print(f"{lines} lines: {len(turns):3} orders, torn in pencil: {pencil:3}, torn with sheets: {ink}")
