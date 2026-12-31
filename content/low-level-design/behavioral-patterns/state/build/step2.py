# step2.py: the table on the fridge. The machine is a text that you can see as a whole.
import sys
from step1 import EVENTS, play, wait_text

GRID = """
         open          ready      close             lost               bye           timer
OFF      OPENING/dial  .          .                 .                  .             .
OPENING  .             OPEN/show  CLOSING/bye       WAITING/wait       OFF/busy      WAITING/wait
OPEN     .             .          CLOSING/hide+bye  WAITING/hide+wait  OFF/hide      .
CLOSING  .             .          .                 OFF                OFF           OFF
WAITING  OPENING/dial  .          OFF/stop          .                  .             OPENING/dial
"""
WORDS = {"bye": "say bye", "busy": "show busy"}

def load(grid):
    head, *rows = [line.split() for line in grid.strip().splitlines()]
    states, table = [row[0] for row in rows], {}
    for state, *cells in rows:
        if len(cells) != len(head):
            raise ValueError(f"{state}: {len(cells)} squares filled in, {len(head)} needed")
        for event, cell in zip(head, cells):
            new, _, actions = cell.partition("/")
            if new != "." and new not in states:
                raise ValueError(f"{state} + {event}: nobody knows the state {new!r}")
            table[state, event] = (state if new == "." else new, actions.split("+") if actions else [])
    return table

class Fridge:
    def __init__(self, table):
        self.table, self.state, self.failed = table, "OFF", 0

    def handle(self, event):
        old, (self.state, actions) = self.state, self.table[self.state, event]
        if self.state == "OPEN" or old == "OFF":
            self.failed = 0
        if "wait" in actions:
            self.failed += 1
        return ", ".join(wait_text(self.failed) if a == "wait" else WORDS.get(a, a) for a in actions)

TABLE = load(GRID)

if __name__ == "__main__":
    play(Fridge(TABLE), sys.argv[1:] or ["open", "lost", "timer", "ready"])
