# Step 4: a test shop that is odd on purpose, so that habits fail early. Run: python3 step4.py [tries]
import copy, json, random, sys
from step1 import READERS, SHOP, lorenz
from step2 import right

def shake(orders, rng):                          # everything that was never promised, a little different each time
    rng.shuffle(orders)
    for o in orders:
        if o["status"] == "paid" and rng.random() < .5: o["status"] = f"test_{rng.randrange(16**4):04x}"
        keys = list(o) + [f"x_{rng.randrange(16**4):04x}"]
        o[keys[-1]] = None
        rng.shuffle(keys)
        for k in keys: o[k] = o.pop(k)

def first_failure(reader, tries, seed):
    rng = random.Random(seed)
    for n in range(1, tries + 1):
        orders = copy.deepcopy(SHOP)
        newest = orders[-1]["id"]
        shake(orders, rng)
        for o in orders:
            text = json.dumps(orders if reader is lorenz else o, separators=(",", ":"))
            try: ok = reader(text) == right(reader.__name__, o, o["status"] == "paid", newest)
            except Exception: ok = False
            if not ok: return n
    return None

if __name__ == "__main__":
    tries, shops = int(sys.argv[1]) if len(sys.argv) > 1 else 20, 1000
    print(f"{shops} test runs per reader, {tries} calls in each")
    for reader in READERS:
        found = [first_failure(reader, tries, seed) for seed in range(shops)]
        hits = [n for n in found if n]
        print(f"{reader.__name__:8} caught in {len(hits):4} runs" + (f", on call {sum(hits) / len(hits):.1f} on average" if hits else ""))
