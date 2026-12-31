# The flu shots of the town: 36,600 people, 366 days, six gyms and then seven. Run: python3 town.py
import sys
from datetime import date, timedelta
sys.path.insert(0, "build")
sys.dont_write_bytecode = True
from step1 import even_list, node_of
from step2 import add_node, short_rule

DAYS, PEOPLE = 366, 36_600
LETTERS = {"A to D": 9000, "E to H": 6600, "I to L": 4300, "M to P": 6700, "Q to T": 6800, "U to Z": 3200}
name = lambda d: (date(2024, 1, 1) + timedelta(d)).strftime("%b %-d")       # 2024 has a February 29
number = lambda month, day: (date(2024, month, day) - date(2024, 1, 1)).days + 1
six = even_list(6, DAYS)                                                    # days are counted from 0 here
seven = add_node(six)

if __name__ == "__main__":
    assert sum(LETTERS.values()) == PEOPLE
    print("letters:", *LETTERS.values(), f"  fullest / emptiest = {max(LETTERS.values()) / min(LETTERS.values()):.1f}")
    for g in seven:
        a = f"{name(six[g][0])} to {name(six[g][-1])} ({len(six[g])})" if g in six else ""
        b = f"{name(seven[g][0])} to {name(seven[g][-1])} ({len(seven[g])})" if g in six else f"the days that are missing above ({len(seven[g])})"
        print(f"gym {g}: {a:23} then {b}")
    moved = sum(short_rule(d, 6) != short_rule(d, 7) for d in range(1, DAYS + 1))
    print(f"short rule: {moved} of 366 days change their gym, {moved * 100} cards.  list: {len(seven[7])}, {len(seven[7]) * 100} cards")
    for who, m, d in ("Alba", 12, 17), ("Davi", 3, 21), ("Lucia", 5, 28), ("Rafael", 9, 6), ("Noor", 6, 23), ("5/7 May", 5, 7), ("5/7 July", 7, 5), ("Dec 28", 12, 28):
        n = number(m, d)
        print(f"{who:9} {m}/{d}: day {n:3}, short rule gym {short_rule(n, 6)} -> {short_rule(n, 7)}, list gym {node_of(n - 1, six)} -> {node_of(n - 1, seven)}")
