# The same questions with Enno's notebook: ask once, write it down. python3 step2.py, or python3 step2.py deep
import sys
from step1 import COINS, CANNOT

def plain(amount):                      # returns (coins, calls)
    best, calls = (0 if amount == 0 else CANNOT), 1
    for last in COINS:
        if last <= amount:
            coins, more = plain(amount - last)
            best, calls = min(best, coins + 1), calls + more
    return best, calls

def noted(amount, notebook):            # the same with a notebook: {amount: coins}
    if amount in notebook:
        return notebook[amount], 1
    best, calls = (0 if amount == 0 else CANNOT), 1
    for last in COINS:
        if last <= amount:
            coins, more = noted(amount - last, notebook)
            best, calls = min(best, coins + 1), calls + more
    notebook[amount] = best
    return best, calls

if __name__ == "__main__":
    if sys.argv[1:] == ["deep"]:
        try:
            noted(5000, {})
        except RecursionError as error:
            print("5000 with a notebook:", type(error).__name__)
    else:
        print("amount  coins  calls without  calls with  lines in the notebook")
        for amount in (4, 8, 12, 20, 30):
            notebook = {}
            coins, few = noted(amount, notebook)
            assert plain(amount)[0] == coins
            print(f"{amount:6}  {coins:5}  {plain(amount)[1]:13,}  {few:10}  {len(notebook):21}")
