"""Answers to the exercises. Run: python3 answers.py 1   or 2, 3, 4"""
import sys
from pathlib import Path
from step1 import ABDOU, WALKS, crossing as walks_across
from step2 import cuts
from step3 import SHOP, changes, quiet, saleor, shop_module
from step4 import crossing

def one():                                   # 25 music boxes a week: saw, face paint, saw, and into the box
    walks = WALKS + [("saw", "face paint", 50)]
    print("Abdou's cut now:", walks_across(walks, ABDOU), "of", sum(n for _, _, n in walks))
    for n, moved in cuts(walks, 3)[:2]:
        print(f"{n:3} cross if these move: {', '.join(moved)}")

def two():                                   # three services: catalog, sales, and the rest
    found = quiet(saleor())
    mine = [{"product", "attribute"}, {"checkout", "order", "payment", "discount"}]
    mine.append(set(SHOP) - mine[0] - mine[1])
    n = crossing(found, mine)
    print(f"{n} of {len(found)} changes cross = {n / len(found):.1%}")
    for s in mine:
        touch = [c for c in found if c & s]
        print(f"{' + '.join(sorted(s)):40} {len(touch):4} changes, {sum(not c <= s for c in touch) / len(touch):4.0%} of them cross")

def three():                                 # a list of 40 products, and each shows how many are left
    for name, calls in (("one call per product", 40), ("one call with 40 numbers", 1), ("a copy in the catalog", 0)):
        print(f"{name:25} {calls * 0.5:5.1f} ms  {1 - 0.999 ** calls:6.2%} of the lists miss at least one number")

def divide(items, k):                         # every way to put the items into k groups
    if not items:
        return [[]] if k == 0 else []
    first, rest = items[0], items[1:]
    alone = [[{first}] + p for p in divide(rest, k - 1)] if k else []
    return alone + [p[:i] + [p[i] | {first}] + p[i + 1:] for p in divide(rest, k) for i in range(k)]

def four():                                  # find the cut in 2023, judge it by the two years after
    years, year = {"2023": [], "2024": [], "2025": []}, None
    for line in (Path(__file__).parent / "saleor.txt").read_text().splitlines():
        year = line.split()[1][:4] if line.startswith("@") else year
        years[year].append(line)
    years = {y: quiet(changes(text, shop_module)) for y, text in years.items()}
    ways = divide(SHOP, 5)
    assert len(ways) == 42_525
    best = {y: min(ways, key=lambda s: crossing([c for c in found if len(c) > 1], s)) for y, found in years.items()}
    for y in ("2023", "2025"):
        print(f"best in {y}:", " | ".join(" + ".join(sorted(s)) for s in sorted(best[y], key=lambda s: (-len(s), min(s)))))
    for y, found in years.items():
        old, new = (crossing(found, best[x]) / len(found) for x in ("2023", y))
        print(f"{y}: {len(found)} changes, this cut {old:5.1%}, the best cut for this year {new:5.1%}")

{"1": one, "2": two, "3": three, "4": four}[sys.argv[1]]()
