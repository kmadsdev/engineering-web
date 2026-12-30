# Step 5: break it. total is called amount from now on, while 6 servers are replaced one by one.
# Run: python3 step5.py one | steps | skip
import json, random, sys
VERSION = {                                      # which names it writes, which one it reads
    "A": (["total"], "total"), "B": (["total", "amount"], "total"),
    "C": (["total", "amount"], "amount"), "D": (["amount"], "amount")}

def deploy(old, new, rng, servers=6, orders=100):       # after each replaced server come 100 orders
    fleet, lost = [old] * servers, 0
    for i in range(servers):
        fleet[i] = new
        for _ in range(orders):
            names, _ = VERSION[rng.choice(fleet)]       # one server writes the row
            row = json.dumps({n: 12990 for n in names})
            _, name = VERSION[rng.choice(fleet)]        # another one reads it a moment later
            lost += name not in json.loads(row)
    return lost

if __name__ == "__main__":
    plan = {"one": "AD", "steps": "ABCD", "skip": "ACD"}[sys.argv[1]]
    rng = random.Random(7)
    for old, new in zip(plan, plan[1:]):
        print(f"{old} -> {new}: {deploy(old, new, rng):3} of 600 orders couldn't be read")
