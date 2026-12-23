# Istio in 2019: how often did a change touch more than one of the services that became istiod?  Run: python3 istio.py
from collections import Counter
from pathlib import Path
from step3 import changes, pairs, quiet
SERVICES = ["galley", "pilot", "security"]       # security is Citadel. mixer is in the file, but it stayed outside
found = changes((Path(__file__).parent / "istio.txt").read_text().splitlines(), lambda p: p if p in SERVICES else None)
size = Counter(len(c) for c in found)
alone, both = pairs(found)
print(f"{len(found):,} changes touch at least one of the three")
for n in sorted(size):
    print(f"  {n} service{'s' if n > 1 else ' '}: {size[n]:5,}  {size[n] / len(found):5.1%}")
for s in SERVICES:
    n = sum(c == {s} for c in found)
    print(f"{s:9} {alone[s]:4} changes, {n:4} of them alone = {n / alone[s]:.0%}")
