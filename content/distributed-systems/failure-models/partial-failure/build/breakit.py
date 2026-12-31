# Break it: the client makes a new number for each try. It takes one word, fresh or same.
import sys
from itertools import count
from step1 import WORLDS, call
from step3 import NumberedBank

way = sys.argv[1] if len(sys.argv) > 1 else "fresh"
if way not in ("fresh", "same"):
    sys.exit("say fresh or same")
for world, name in WORLDS.items():
    bank, new = NumberedBank(), count(17)
    number = next(new)
    call(bank, world, 100, number)
    if way == "fresh":
        number = next(new)
    call(bank, "fine", 100, number)
    print(f"{name:22}book of the bank: {sorted(bank.book)}  balance {bank.balance}")
