# Answers of the exercises: python3 answers.py 1 | 2 | 3 | 4 | 5
import copy, json, math, random, sys
from step1 import READERS, SHOP, finn
from step2 import CHANGES, try_out
from step3 import answer_changed, contract
from step5 import VERSION, deploy

def one():                                       # a rule with a third way
    def careful(text): return {"open": "wait", "paid": "SHIP"}.get(json.loads(text)["status"], "ask a person")
    for status in ("open", "paid", "partially_paid", "refunded", "PAID"):
        text = json.dumps({"status": status})
        print(f"{status:15} old rule: {finn(text):5} new rule: {careful(text)}")

def two():                                       # let the readers you know be the check
    for name, change in CHANGES.items():
        orders = copy.deepcopy(SHOP)
        if change: [change(o) for o in orders]
        paper = any(kind == "BREAKS" for kind, _ in answer_changed(contract(SHOP), contract(orders)))
        real = [r.__name__ for r in READERS if try_out(change, r) != "fine"]
        print(f"{name:25} paper: {'breaks' if paper else '-':7} readers: {', '.join(real)}")

def three():                                     # the way back, and rows that lie in the store
    rng = random.Random(7)
    for old, new in ("DC", "CB", "BA", "DB"): print(f"{old} -> {new}: {deploy(old, new, rng):3} of 600 orders couldn't be read")
    for writer in "AD":                          # and now a row that has been in the store for a while
        ok = [v for v in "ABCD" if VERSION[v][1] in VERSION[writer][0]]
        print(f"a stored row of version {writer} can be read by:", ", ".join(ok))

def four():                                      # how many clients until one of them has a habit
    for one_in in (100, 1000, 10000):
        n = math.log(0.5) / math.log(1 - 1 / one_in)
        print(f"habit of 1 client in {one_in:6,}: an even chance at {n:7,.0f} clients")

def five():                                      # oddness that a second try hides
    for share in (0.05, 0.5, 1.0):
        print(f"odd in {share:4.0%} of the answers: a client that tries 3 times fails in {share ** 3:8.4%} of its calls")

if __name__ == "__main__": [one, two, three, four, five][int(sys.argv[1]) - 1]()
