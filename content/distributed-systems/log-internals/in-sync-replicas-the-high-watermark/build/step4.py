# Step 4: the first clerk changes, by the rule of the first years: strike everything the board didn't show yet, then copy.
import sys
from step1 import evening

def by_board(clerk, leader):
    return min(clerk.end(), clerk.board)              # keep the lines before this one

def join(clerk, leader, rule):
    keep = rule(clerk, leader)
    struck, clerk.book, clerk.hand = clerk.book[keep:], clerk.book[:keep], []
    return struck

def copy_all(clerk, leader):
    clerk.book += leader.book[clerk.end():]
    clerk.board = leader.board

def start():
    p, ragnar, thora, isidor = evening(103)
    p.in_sync.remove(isidor)                          # his hand hurts, two are on the list
    p.sell("lot 104, herring, Basil")
    p.fetch(thora)                                    # the board says 104 now, and Basil gets his slip
    assert ragnar.board == 105 and thora.board == 104 # Thora still knows the board of a line ago
    return ragnar, thora

def walk(rule):
    """Thora goes for a short walk. She's back, and before she has copied anything Ragnar faints."""
    ragnar, thora = start()
    struck = join(thora, ragnar, rule)
    return ragnar, thora, struck

def split(rule):
    """The light goes out. Thora's last line wasn't dry and is gone. She's back first and sells on."""
    ragnar, thora = start()
    thora.book.pop()
    thora.book += ["lot 104, herring, a stranger", "lot 105, cod, Orla"]
    struck = join(ragnar, thora, rule)
    copy_all(ragnar, thora)
    return ragnar, thora, struck

def report(rule):
    ragnar, thora, struck = walk(rule)
    print("walk :", f"Thora strikes {struck or 'nothing'}, her book ends with {thora.book[-1]!r}")
    print("       Basil's slip for 104 is", "still true" if any("Basil" in line for line in thora.book) else "worth nothing")
    ragnar, thora, struck = split(rule)
    print("split:", f"Ragnar strikes {struck or 'nothing'}")
    print("       line 104 at Ragnar:", ragnar.book[104], "| at Thora:", thora.book[104])

if __name__ == "__main__":
    report(by_board)
