# Break it: ten services and one shared library, taken from the same history.  Run: python3 shared.py
from step3 import SHOP, changes, quiet, saleor

def module(path):
    name = path.split("/")[-1]               # core and graphql/core: what everybody uses
    return name if name in SHOP + ["core"] else None

kept = [c for c in saleor(module) if len(c - {"core"}) <= 5]
library = [c for c in kept if "core" in c]
free = sum(len(c - {"core"}) > 1 for c in kept)
locked = sum(len(c - {"core"}) > 1 or "core" in c for c in kept)
print(f"{len(kept)} changes, {len(library)} of them touch the shared library")
print(f"every service takes a new library when it likes:  {free:4} changes need several services, {free / len(kept):.1%}")
print(f"all ten take it at the same moment:               {locked:4} changes need several services, {locked / len(kept):.1%}")
print(f"releases caused by the library alone, all at once: {len(library)} x {len(SHOP)} = {len(library) * len(SHOP):,}")
