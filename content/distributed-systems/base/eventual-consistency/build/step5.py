# Step 5: "gone" pages take up room, so they are thrown out after 10 weeks. Dagny is away for a while.
import sys
from step4 import ASPIC, GONE, readable
from step3 import meet

def aspic_after(away, keep):
    """Berit marks the page in week 0. Three sisters meet every week, Dagny joins again after `away` weeks."""
    books = {n: {"aspic": ASPIC} for n in ("Alma", "Berit", "Corinna", "Dagny")}
    books["Berit"]["aspic"] = GONE
    for week in range(1, away + 5):
        for book in books.values():
            if week > keep and book.get("aspic") == GONE:
                del book["aspic"]                                  # the page is really thrown out now
        here = ["Alma", "Berit", "Corinna"] + (["Dagny"] if week >= away else [])
        for a, b in zip(here, here[1:] + here[:1]):
            meet(books[a], books[b])
    return sum("aspic" in readable(b) for b in books.values())

if __name__ == "__main__":
    keep = 10
    for away in [2, 9, 10, 11, 12, 20]:
        n = aspic_after(away, keep)
        print(f"Dagny comes back in week {away:>2}: {n} of 4 books show the aspic" + ("   <- it's back" if n else ""))
