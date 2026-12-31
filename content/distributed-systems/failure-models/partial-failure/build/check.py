# The checker: every world for the first try, every world for the second, and a third try that gets through.
from collections import Counter
from itertools import product
from step1 import Bank, WORLDS, call
from step3 import NumberedBank

ALL = ["fine", *WORLDS]

def count(make_bank, request, runs):
    paid = Counter()
    for tries in runs:
        bank = make_bank()
        for world in tries:                  # until an answer comes
            if call(bank, world, *request):
                break
        paid[(500 - bank.balance) // 100] += 1
    return paid

if __name__ == "__main__":
    three = [(a, b, "fine") for a, b in product(ALL, ALL)]
    rows = {"never again": count(Bank, (100,), [(a,) for a in ALL]),
            "again, without a number": count(Bank, (100,), three),
            "again, with number 17": count(NumberedBank, (100, 17), three)}
    print(f"{'after silence':26}{'runs':>5}{'not paid':>10}{'once':>6}{'twice':>7}{'3 times':>9}")
    for name, paid in rows.items():
        print(f"{name:26}{sum(paid.values()):5}{paid[0]:10}{paid[1]:6}{paid[2]:7}{paid[3]:9}")
    assert rows["again, with number 17"] == {1: 25}, "the number doesn't keep its promise"
