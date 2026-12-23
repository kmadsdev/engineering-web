# Step 3: a real list. Which parts of a program change together?
# Run: python3 step3.py                     saleor.txt, a real web shop, 2023 to 2025
#      python3 step3.py FOLDER [LEVELS]     your own git repository, cut after that many folder names
import subprocess, sys
from collections import Counter
from itertools import combinations
from pathlib import Path

SHOP = "account attribute checkout discount giftcard order payment product shipping warehouse".split()

def changes(lines, module):
    """The output of git log becomes one set of modules per change."""
    found = []
    for line in lines:
        if line.startswith("@"):
            found.append(set())
        elif line.strip() and (m := module(line.strip())):
            found[-1].add(m)
    return [c for c in found if c]

def shop_module(path):                       # graphql/order and order are both "order"
    return path.split("/")[-1] if path.split("/")[-1] in SHOP else None

def saleor(module=shop_module):
    return changes((Path(__file__).parent / "saleor.txt").read_text().splitlines(), module)

def from_git(folder, levels):
    log = subprocess.run(["git", "-C", folder, "log", "--no-merges", "--no-renames", "--name-only", "--format=@%h %cs"],
                         capture_output=True, text=True, check=True).stdout
    return changes(log.splitlines(), lambda p: "/".join(p.split("/")[:-1][:levels]) or "(top)")

def pairs(found):
    alone, both = Counter(), Counter()
    for c in found:
        alone.update(c)
        both.update(combinations(sorted(c), 2))
    return alone, both

def quiet(found, most=5):                    # a change that touches more modules than this is a cleaning day
    return [c for c in found if len(c) <= most]

if __name__ == "__main__":
    found = from_git(sys.argv[1], int((sys.argv[2:] or ["1"])[0])) if sys.argv[1:] else saleor()
    kept = quiet(found)
    alone, both = pairs(kept)
    _, raw = pairs(found)
    print(f"{len(found)} changes, {len(found) - len(kept)} of them touch more than 5 modules and are left out")
    print(f"{sum(len(c) == 1 for c in kept)} of the {len(kept)} others stay inside one module\n")
    print("pair                      all  left  share of the smaller one's changes")
    for (a, b), n in sorted(both.items(), key=lambda x: (-x[1], x[0]))[:8]:
        print(f"{a + ' + ' + b:24} {raw[a, b]:4} {n:5}  {n / min(alone[a], alone[b]):5.0%}")
    if not sys.argv[1:]:
        print(f"weakest of the 45 pairs    all {min(raw.values())}, left {min(both[p] for p in raw)}")
