# Answers to the exercises: python3 answers.py 1, 2, 3 or 4
import sys
from step1 import OverBudget
from step2 import NR, load, round_of
from step3 import with_version

def one():                                      # 20 buyers of $50 instead of $400
    saved, refused, _, total = round_of(with_version, 20, price=50)
    print(f"{saved} saved, {refused} refused, total {total}")

def two():                                      # when does every second attempt fail? n * t = 0.5
    for ms in (5, 20, 50, 180):
        print(f"{ms:>3} ms from reading to saving: half fail at {0.5 / (ms / 1000):.1f}/s, the wall is at {1 / (ms / 1000):.1f}/s")

def one_statement(db, name, price, all_are_here):
    all_are_here()
    db.execute("BEGIN IMMEDIATE")               # line and check in one transaction
    changed = db.execute("""UPDATE orders SET version = version + 1 WHERE id = ?
        AND (SELECT sum(price) FROM lines WHERE order_id = orders.id) + ? <= budget""", (NR, price)).rowcount
    if changed: db.execute("INSERT INTO lines VALUES (?, ?, ?)", (NR, name, price))
    db.execute("COMMIT")
    if not changed: raise OverBudget("the budget is used up")
    return 0

def three():
    print("saved, refused, repeats, total:", *round_of(one_statement, 20))

def four():                                     # the limit of 2,000 in two halves, 750 used in each
    halves = {"Ronja": [750, 1000], "Emil": [750, 1000]}
    used, limit = halves["Ronja"]
    print("left in both halves:", sum(l - u for u, l in halves.values()))
    print("Mia wants 400, Ronja has", limit - used, "->", "saved" if used + 400 <= limit else "refused")
    halves["Emil"][1] -= 150; halves["Ronja"][1] += 150           # Ronja borrows a part of Emil's limit first
    used, limit = halves["Ronja"]
    print("after borrowing 150 she has", limit - used, "->", "saved" if used + 400 <= limit else "refused")
    assert sum(l for _, l in halves.values()) == 2000

{"1": one, "2": two, "3": three, "4": four}[sys.argv[1]]()
