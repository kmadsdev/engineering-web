# Step 2: don't ask Hanne or Abdou, try every cut.  Run: python3 step2.py
from itertools import combinations
from step1 import WALKS, crossing

def cuts(walks, smallest):
    """Every way to move some benches across, if each house keeps at least `smallest` of them. Best first."""
    benches = sorted({b for a, b, _ in walks} | {a for a, _, _ in walks})
    first, rest = benches[0], benches[1:]                    # the first bench stays, or each cut would come twice
    found = [set(c) for r in range(smallest, len(rest) + 1) for c in combinations(rest, r)
             if len(benches) - r >= smallest]
    return sorted(((crossing(walks, m), sorted(m)) for m in found), key=lambda x: (x[0], x[1]))

def show(title, walks, smallest):
    found = cuts(walks, smallest)
    print(f"{title}: {len(found)} cuts, the best and the worst")
    everything = {b for w in walks for b in w[:2]}
    for n, moved in (found[0], found[-1]):
        moved = min(moved, sorted(everything - set(moved)), key=len)          # which half moves doesn't matter
        print(f"  {n:3} cross if these move: {', '.join(moved)}")

if __name__ == "__main__":
    show("Any cut", WALKS, 1)
    show("At least 3 benches in each house", WALKS, 3)
    second_box = [w for w in WALKS if w != ("strings", "wheels", 15)]
    show("The same with a second box of screws", second_box, 3)
