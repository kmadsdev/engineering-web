"""Counts comparisons. Run: python3 count.py (worst case), python3 count.py orders (five orders of
input) or python3 count.py graph (against the length of the list)"""
import itertools, math, random, sys
import halves
sys.path.insert(0, "build")
import step1, step2, step3, step4

def looks(way, days):
    step1.looks = 0
    after = way([(day, place) for place, day in enumerate(days)])
    assert [day for day, _ in after] == sorted(days)
    return step1.looks

def formula(n):
    rounds = math.ceil(math.log2(n)) if n > 1 else 0
    return n * rounds - 2 ** rounds + 1

def hardest(days):
    """Undo a merge that took turns, in both halves again: every merge runs to its last photo."""
    return hardest(days[::2]) + hardest(days[1::2]) if len(days) > 1 else days

def floor(n):
    return math.ceil(math.lgamma(n + 1) / math.log(2))

def orders(n, dice):
    new = max(1, n // 100)
    old = sorted(dice.randrange(10 ** 9) for _ in range(n))
    mixed = old[:]
    dice.shuffle(mixed)
    late = old[new:] + [dice.randrange(10 ** 9) for _ in range(new)]
    size = n // 40
    pieces = [x for k in range(0, n, size) for x in sorted(mixed[k:k + size])]
    return {"random": mixed, "in order": old, "backwards": old[::-1], "1 % new at the end": late, "40 sorted pieces": pieces}

class Day:
    seen = 0
    def __init__(self, day): self.day = day
    def __lt__(self, other):
        Day.seen += 1
        return self.day < other.day

if __name__ == "__main__" and sys.argv[1:] == ["orders"]:
    n = 100_000
    print(f"{n:,} photos, comparisons in thousands   pieces   step2   step4   Python {sys.version_info[0]}.{sys.version_info[1]}")
    for name, days in orders(n, random.Random(35)).items():
        Day.seen = 0
        sorted(map(Day, days))
        pieces = len(step3.find_runs([(day, "") for day in days]))
        print(f"  {name:34} {pieces:9,} {looks(step2.sort, days) / 1000:8,.0f} {looks(step4.sort, days) / 1000:7,.0f} {Day.seen / 1000:8,.0f}")
    print(f"  no sort can promise less than {floor(n) / 1000:24,.0f}")
elif __name__ == "__main__" and sys.argv[1:] == ["graph"]:
    print("comparisons per photo. Random with halves.py and step4, the others with step4")
    print("      n   halves   step4   1 % new   in order   no sort can promise less")
    for k in range(4, 17):
        some = orders(2 ** k, random.Random(k)) if k > 5 else None
        dice = random.Random(k)
        mixed = [dice.randrange(10 ** 9) for _ in range(2 ** k)]
        late = looks(step4.sort, some["1 % new at the end"]) / 2 ** k if some else float("nan")
        print(f"{2 ** k:7,} {looks(halves.sort, mixed) / 2 ** k:8.2f} {looks(step4.sort, mixed) / 2 ** k:7.2f} {late:9.2f} {looks(step4.sort, sorted(mixed)) / 2 ** k:10.2f} {math.lgamma(2 ** k + 1) / math.log(2) / 2 ** k:10.2f}")
elif __name__ == "__main__":
    for n in range(1, 201):
        assert looks(halves.sort, hardest(list(range(n)))) == formula(n)
    print("n = 1 to 200: the hardest order needs exactly as many looks as the formula says")
    for n in range(1, 9):
        assert max(looks(halves.sort, p) for p in itertools.permutations(range(n))) == formula(n)
    print("n = 1 to 8: none of all orders needs more")
    print("        n   at most   no sort can promise less")
    for n in (8, 200, 800, 1000, 10 ** 6):
        print(f"{n:9,} {formula(n):10,} {floor(n):10,}   {100 * formula(n) / floor(n) - 100:.1f} % above")
    dice, thousand = random.Random(1), []
    for _ in range(200):
        days = list(range(1000))
        dice.shuffle(days)
        thousand.append(looks(halves.sort, days))
    print(f"1,000 photos in 200 random orders: {min(thousand):,} to {max(thousand):,}, mean {sum(thousand) / 200:,.0f}")
