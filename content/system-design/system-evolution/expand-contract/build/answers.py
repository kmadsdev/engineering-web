# Answers of the exercises: python3 answers.py 1 | 3 | 4
import sys
from step2 import FIRST, LAST
from step3 import Shop
from step4 import one, two, three, four, five, to, play

if sys.argv[1] == "1":
    n, seconds, per_second = 40, 10, 60
    turns = sum(range(n // 2)) + sum(n - i for i in range(n // 2, n))
    print(f"{turns} turns x {seconds} s x {per_second}/s = {turns * seconds * per_second:,} of {n * n * seconds * per_second:,} requests = {100 * turns / n ** 2:.0f} %")

def old_from_new(shop):
    shop.db.execute("UPDATE customers SET name = rtrim(first_name || ' ' || last_name)")

if sys.argv[1] == "3":
    for name, way in (("fill name, then B", (old_from_new, to("B"))), ("C, fill name, then B", (to("C"), old_from_new, to("B")))):
        shop = play(one, two, three, four, five, *way)
        print(f"{name:22}{shop.failed:4} failed{shop.wrong:4} wrong")

def trigger(shop):
    shop.db.execute(f"""CREATE TRIGGER both_forms AFTER UPDATE OF name ON customers BEGIN
        UPDATE customers SET first_name = {FIRST}, last_name = {LAST} WHERE id = new.id; END""")

if sys.argv[1] == "4":
    for name, way in (("without a trigger", (one, to("B", 12), three, two, four)), ("with the trigger", (one, trigger, to("B", 12), three, two, four))):
        shop = play(*way)
        print(f"{name:22}{shop.failed:4} failed{shop.wrong:4} wrong   rows that differ before step 4: {shop.gate}")
