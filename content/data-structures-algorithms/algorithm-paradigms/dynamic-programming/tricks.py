# Smaller and faster tables. python3 tricks.py bits, or sums, window
import sys
from collections import deque

def bag_bits(things, limit):                # one row of numbers, and one bit per cell for the way back
    if limit < 0 or any(kilos < 0 for _, kilos, _ in things):
        raise ValueError("no negative weights")
    row, came = [0] * (limit + 1), []
    for _, kilos, worth in things:
        bits = 0
        for c in range(limit, kilos - 1, -1):
            if row[c - kilos] + worth > row[c]:
                row[c] = row[c - kilos] + worth
                bits |= 1 << c
        came.append(bits)
    c, names = limit, []
    for i in range(len(things) - 1, -1, -1):
        if came[i] >> c & 1:
            names.append(things[i][0])
            c -= things[i][1]
    return row[limit], names, came

def sums(numbers, limit):                   # which sums can be made, each number used at most once? Bit s = sum s
    if limit < 0 or any(x < 0 for x in numbers):
        raise ValueError("no negative numbers")
    can, full = 1, (1 << limit + 1) - 1
    for x in numbers:
        can |= can << x & full
    return can

def limited(amount, till):                  # till: {coin: how many}. Returns (fewest coins or None, looks)
    if amount < 0 or any(coin < 1 or many < 0 for coin, many in till.items()):
        raise ValueError("an amount from 0 on, and coins from 1 on")
    row, looks = [0] + [None] * amount, 0
    for coin, many in till.items():
        new = list(row)
        for first in range(min(coin, amount + 1)):
            window = deque()                # (place, coins used - place), the best in front
            for place, a in enumerate(range(first, amount + 1, coin)):
                if row[a] is not None:
                    while window and window[-1][1] >= row[a] - place:
                        window.pop()
                        looks += 1
                    window.append((place, row[a] - place))
                while window and window[0][0] < place - many:
                    window.popleft()
                looks += 1
                new[a] = window[0][1] + place if window else None
        row = new
    return row[amount], looks

def limited_slow(amount, till):             # the same, tries each number of coins
    if amount < 0 or any(coin < 1 or many < 0 for coin, many in till.items()):
        raise ValueError("an amount from 0 on, and coins from 1 on")
    row, looks = [0] + [None] * amount, 0
    for coin, many in till.items():
        new = [None] * (amount + 1)
        for a in range(amount + 1):
            for n in range(min(many, a // coin) + 1):
                looks += 1
                if row[a - n * coin] is not None and (new[a] is None or row[a - n * coin] + n < new[a]):
                    new[a] = row[a - n * coin] + n
        row = new
    return row[amount], looks

THINGS = [("soap", 1, 2), ("honey", 2, 5), ("cheese", 5, 9), ("oil", 6, 10)]

if __name__ == "__main__":
    word = sys.argv[1] if len(sys.argv) == 2 else ""
    if word == "bits":
        worth, names, came = bag_bits(THINGS, 7)
        print("kilos   7 6 5 4 3 2 1 0")
        for (name, _, _), bits in zip(THINGS, came):
            print(f"{name:7}", *f"{bits:08b}")
        print("worth", worth, "with", " and ".join(names))
    elif word == "sums":
        can = 1
        print(f"start    {can:015b}")
        for x in (1, 2, 5, 6):
            can |= can << x
            print(f"+ {x} kg   {can:015b}")
    elif word == "window":
        for many in (100, 200, 1000):
            till = {1: many, 4: many, 6: many}
            slow, fast = limited_slow(1000, till), limited(1000, till)
            assert slow[0] == fast[0]
            print(f"{many:5} of each coin: 1,000 takes {fast[0]} coins, looks {slow[1]:9,} and {fast[1]:6,}")
    else:
        sys.exit("python3 tricks.py bits, or sums, window")
