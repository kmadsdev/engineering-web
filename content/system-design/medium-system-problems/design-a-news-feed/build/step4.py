# Step 4: scrolling while others post. Position or cursor? Run: python3 step4.py
from step1 import NEW, OLD
from step2 import fill_in
from step3 import candidates, post, walls

def page_by_position(who, start, n=2):
    return fill_in([pid for pid, _ in candidates(who)[start:start + n]])

def page_by_cursor(who, before=None, n=2):           # before = the last number that was shown
    ids = [pid for pid, _ in candidates(who) if before is None or pid < before][:n]
    return fill_in(ids), ids[-1] if ids else None

if __name__ == "__main__":
    for p in OLD + NEW: post(*p)
    first, cursor = page_by_cursor("Rui")
    print("page 1            ", [r[0] for r in first], " cursor", cursor)
    post("Ana", "Now the sun is up")                 # arrives while Rui reads page 1
    print("page 2 by position", [r[0] for r in page_by_position("Rui", 2)])
    print("page 2 by cursor  ", [r[0] for r in page_by_cursor("Rui", cursor)[0]])
