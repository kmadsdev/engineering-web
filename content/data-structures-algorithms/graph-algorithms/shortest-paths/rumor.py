"""Three routers in a row tell each other their distances to a network behind the last one. Its cable breaks.
python3 rumor.py          every router believes its neighbor
python3 rumor.py whole    everybody knows the whole map and works it out alone
"""
import sys
sys.path.insert(0, "build")
from step1 import INF
from step2 import both_ways, dijkstra

if sys.argv[1:] == ["whole"]:
    cables = [("A", "B", 1), ("B", "C", 1), ("C", "network", 1)]
    for name, left in (("before", cables), ("after", cables[:-1])):
        print(name, *(f"{r}: {dijkstra(both_ways(left), r)[0].get('network', 'no way')}" for r in "ABC"))
else:
    LIMIT = 16                                        # RIP calls 16 infinity
    far, turn = {"A": 3, "B": 2, "C": 1}, 0
    print(f"{'the cable breaks':18}A {far['A']:2}  B {far['B']:2}  C lost its way")
    far["C"] = LIMIT
    while min(far.values()) < LIMIT:
        turn += 1
        old = dict(far)
        far = {"A": min(LIMIT, old["B"] + 1), "B": min(LIMIT, min(old["A"], old["C"]) + 1), "C": min(LIMIT, old["B"] + 1)}
        print(f"{f'after round {turn}':18}A {far['A']:2}  B {far['B']:2}  C {far['C']:2}")
    print(f"{turn} rounds, one every 30 seconds: {turn * 30 / 60:.0f} minutes")
