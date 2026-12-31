# Four ways to divide twelve partitions, before and after C3 dies. Run: python3 assignors.py
from math import ceil
P, ALL, REST = 12, ["C1", "C2", "C3", "C4"], ["C1", "C2", "C4"]

def range_(members, partitions=P):
    least, extra, out, at = *divmod(partitions, len(members)), {}, 0
    for i, m in enumerate(members):
        n = least + (i < extra)
        out.update({p: m for p in range(at, at + n)}); at += n
    return out

def round_robin(members): return {p: members[p % len(members)] for p in range(P)}

def sticky(members, old):
    new = {p: m for p, m in old.items() if m in members}
    for p in range(P):
        if p not in new: new[p] = min(members, key=lambda m: (sum(o == m for o in new.values()), m))
    return new

def show(a, members): return "  ".join(f"{m} {' '.join(str(p) for p in range(P) if a[p] == m):<9}" for m in members)

rows = [("range", range_(ALL), range_(REST)), ("round robin", round_robin(ALL), round_robin(REST)),
        ("sticky", range_(ALL), sticky(REST, range_(ALL)))]
for name, a, b in rows:
    moved = [p for p in range(P) if a[p] != b[p] and a[p] != "C3"]
    print(f"{name:<12} before  {show(a, ALL)}\n{'':<12} after   {show(b, REST)}")
    print(f"{'':<12} taken from a healthy member: {len(moved)} {moved if moved else ''}")
assert [len([p for p in range(P) if a[p] != b[p] and a[p] != "C3"]) for _, a, b in rows] == [1, 6, 0]
three = [range_(ALL, 5) for _ in range(3)]
print("range, three topics with 5 partitions each:", ", ".join(f"{m} {sum(list(t.values()).count(m) for t in three)}" for m in ALL))
