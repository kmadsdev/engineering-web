# Counts comparisons, rounds and calls. python3 counts.py school | inputs | average | worst | depth | select | killer | insurance | slow
import math
import random
import statistics
import sys
from itertools import permutations
sys.path.insert(0, __file__.rpartition("counts.py")[0] + "build")
from opponent import attack, middle, quicksort_mid3                     # noqa: E402
from hands import one_hand                                             # noqa: E402
from step1 import heights                                               # noqa: E402
from step2 import split                                                 # noqa: E402
from step3 import Counted, looks, quicksort3, split3                                       # noqa: E402
from step4 import heapsort                                             # noqa: E402


def mean(n):
    """Comparisons that quicksort needs on average, with n - 1 for each split."""
    return 2 * (n + 1) * sum(1 / i for i in range(1, n + 1)) - 4 * n


def mean_select(n, k):
    """The same for the k-th smallest alone, k from 1 (Knuth 1971)."""
    h = [0.0]
    for i in range(1, n + 2):
        h.append(h[-1] + 1 / i)
    return 2 * (n + 3 + (n + 1) * h[n] - (k + 2) * h[k] - (n + 3 - k) * h[n + 1 - k])


def best(n, memo={0: 0, 1: 0}):
    if n not in memo:
        memo[n] = n - 1 + best((n - 1) // 2) + best(n - 1 - (n - 1) // 2)
    return memo[n]


RULES = {"first": lambda a, lo, hi: lo, "middle place": lambda a, lo, hi: (lo + hi) // 2,
         "random": lambda a, lo, hi: random.randint(lo, hi),
         "middle of three": lambda a, lo, hi: middle(a, lo, (lo + hi) // 2, hi),
         "ninther": lambda a, lo, hi: ninther(a, lo, hi)}


def ninther(a, lo, hi):
    if hi - lo < 40:
        return middle(a, lo, (lo + hi) // 2, hi)
    s = (hi - lo) // 8
    m = (lo + hi) // 2
    return middle(a, middle(a, lo, lo + s, lo + 2 * s), middle(a, m - s, m, m + s), middle(a, hi - 2 * s, hi - s, hi))


def run(values, rule, way=split):
    """Comparisons and the depth of the open calls, with the larger side always second and in a loop of its own."""
    a = [Counted(v) for v in values]
    Counted.looks = 0
    work, deepest = [(0, len(a) - 1, 1)], 0
    while work:
        lo, hi, level = work.pop()
        if lo < hi:
            deepest = max(deepest, level)
            p = RULES[rule](a, lo, hi)
            a[lo], a[p] = a[p], a[lo]
            m = way(a, lo, hi)
            work += [(lo, m - 1, level + 1), (m + 1, hi, level + 1)]
    assert all(not a[i + 1] < a[i] for i in range(len(a) - 1))
    return Counted.looks - max(0, len(a) - 1), deepest


def scene(line, three=False, wanted=None):
    """The school's way: one look for each child and round, everybody works at the same time."""
    seen = rounds = 0
    groups = [(0, list(line))]
    while groups:
        after = []
        for start, g in groups:
            if len(g) < 2:
                continue
            first, others = g[0], g[1:]
            seen += len(others)
            left = [c for c in others if c < first]
            same = [c for c in others if c == first] if three else []
            right = [c for c in others if (c > first if three else c >= first)]
            for s, part in ((start, left), (start + len(left) + len(same) + 1, right)):
                if wanted is None or s <= wanted < s + len(part):
                    after.append((s, part))
        rounds += any(len(g) > 1 for _, g in groups)
        groups = after
    return seen, rounds


def school():
    random.seed(1)
    line = random.sample(range(1, 401), 400)
    print("Friday:  place", line[0], "for the first in line. Looks and rounds:", *scene(line))
    many = [scene(random.sample(line, 400)) for _ in range(2000)]
    print(f"2,000 mixed lines: {statistics.mean(m[0] for m in many):,.0f} looks, {min(m[0] for m in many):,} to "
          f"{max(m[0] for m in many):,}. {statistics.mean(m[1] for m in many):.1f} rounds")
    print(f"formula: {mean(400):,.0f} looks. Each with each: {400 * 399 // 2:,}")
    print("Monday, in order:", *scene(range(1, 401)))
    medals = [0] * 220 + [1] * 100 + [2] * 50 + [3] * 20 + [4] * 10
    random.shuffle(medals)
    print("medals, two groups:", *scene(medals), "  three groups:", *scene(medals, True))
    ten = [scene(random.sample(line, 400), wanted=390)[0] for _ in range(2000)]
    print(f"ten tallest: {statistics.mean(ten):,.0f} looks, formula {mean_select(400, 391):,.0f}")


def inputs(n=4096):
    random.seed(36)
    organ = list(range(n // 2)) + list(range(n // 2))[::-1]
    lines = {"mixed": None, "in order": range(n), "backwards": range(n)[::-1], "up, then down": organ,
             "4 values, mixed": None}
    print(f"comparisons for {n:,} values, divided by n log2 n = {n * math.log2(n):,.0f}")
    print(f"{'':16}" + "".join(f"{r:>17}" for r in RULES))
    for name, line in lines.items():
        many = [line] if line else [[random.randrange(4) for _ in range(n)] if name[0] == "4" else random.sample(range(n), n) for _ in range(10)]
        print(f"{name:16}" + "".join(f"{statistics.mean(run(m, r)[0] for m in many) / (n * math.log2(n)):17.2f}" for r in RULES))


def average():
    print("   n   all orders, one hand    formula   two hands")
    for n in range(2, 9):
        orders = list(permutations(range(n)))
        one, two = ([run(o, "first", w)[0] for o in orders] for w in (one_hand, split))
        assert abs(statistics.mean(one) - mean(n)) < 1e-9
        print(f"{n:4} {statistics.mean(one):18.3f} {mean(n):14.3f} {statistics.mean(two):11.3f}")
    for n in (8, 400, 4096, 1_000_000):
        print(f"{n:9,}: best {best(n):13,}  mean {mean(n):13,.0f}  worst {n * (n - 1) // 2:16,}  log2(n!) {math.lgamma(n + 1) / math.log(2):13,.0f}")


def worst():
    print("n = 8, all 40,320 orders, one hand")
    print("measure          least  mean  most  orders with the most  one of them")
    for rule in ("first", "middle place", "middle of three"):
        got = {o: run(o, rule, one_hand)[0] for o in permutations(range(8))}
        top = max(got.values())
        bad = [o for o in got if got[o] == top]
        print(f"{rule:16} {min(got.values()):5} {statistics.mean(got.values()):5.1f} {top:5} {len(bad):21,}  {' '.join(map(str, bad[0]))}")


def calls(values, small_first, rule):
    """How many calls are open inside each other at most."""
    a = list(values)

    def go(lo, hi):
        deepest = 1
        while lo < hi:
            p = RULES[rule](a, lo, hi)
            a[lo], a[p] = a[p], a[lo]
            m = split(a, lo, hi)
            if small_first and m - lo > hi - m:
                deepest, hi = max(deepest, 1 + go(m + 1, hi)), m - 1
            else:
                deepest, lo = max(deepest, 1 + go(lo, m - 1)), m + 1
        return deepest
    return go(0, len(a) - 1)


def depth():
    random.seed(36)
    sys.setrecursionlimit(20_000)
    print(f"{'':16}mixed order{'':18}largest first\n     n  log2 n  left first  smaller first  left first  smaller first")
    for n in (16, 64, 256, 1024, 4096):
        mixed = [random.sample(range(n), n) for _ in range(20)]
        most = [max(calls(m, s, "first") for m in mixed) for s in (False, True)]
        back = [calls(largest_first(n), s, "first") for s in (False, True)]
        assert most[1] <= math.log2(n) + 1 and back[1] <= math.log2(n) + 1
        print(f"{n:6,} {math.log2(n):7.0f} {most[0]:11} {most[1]:14} {back[0]:11,} {back[1]:14}")


def largest_first(n):
    """An order in which the first one of each part is always its largest, under split()."""
    a = list(range(n))
    for hi in range(1, n):                # undo the last exchange of split(a, 0, hi)
        a[0], a[hi] = a[hi], a[0]
    return a


def select_table():
    for k in range(1, 7):                 # the formula against all orders of six
        got = statistics.mean(scene(o, wanted=k - 1)[0] for o in permutations(range(6)))
        assert abs(got - mean_select(6, k)) < 1e-9
    print("  part of the line     k = 1    k = n/100    k = n/10     k = n/2   whole sort")
    for n in (400, 1_000_000):
        print(f"n = {n:9,} " + "".join(f"{mean_select(n, max(1, k)) / n:10.2f} n" for k in (1, n // 100, n // 10, n // 2)) + f" {mean(n) / n:9.1f} n")


def killer(n=400):
    asked, line = attack(quicksort_mid3, n)
    print(f"invented against the middle of three: {asked:,} questions for {n} values")
    print("the list:", *line[:12], "...", *line[-4:])
    for name, rule in (("middle of three", quicksort_mid3), ("with insurance", guarded), ("random pivot", quicksort3)):
        random.seed(36)
        a = [Counted(v) for v in line]
        Counted.looks = 0
        rule(a)
        print(f"  the same list again, {name:16} {Counted.looks:8,}")


def insurance():
    print("     n   middle of three   the same with insurance   heapsort at once")
    for n in (100, 200, 400, 800, 1600):
        random.seed(36)
        line = attack(quicksort_mid3, n)[1]
        print(f"{n:6,} {looks(quicksort_mid3, line):17,} {looks(guarded, line):25,} {looks(lambda a: heapsort(a, 0, len(a) - 1), line):18,}")


def guarded(a, lo=0, hi=None, limit=None):
    """The middle of three again, and heapsort after 2 log2 n splits inside each other."""
    hi = len(a) - 1 if hi is None else hi
    limit = 2 * len(a).bit_length() if limit is None else limit
    if lo < hi:
        if limit == 0:
            return heapsort(a, lo, hi)
        left, right = split3(a, lo, hi, a[middle(a, lo, (lo + hi) // 2, hi)])
        guarded(a, lo, left - 1, limit - 1)
        guarded(a, right + 1, hi, limit - 1)


LOOK = 4      # ns for one look at mixed keys, rounded from "python3 bench.py share"


def slow():
    a = [Counted(h % 10) for h in heights]
    for name, way in (("two hands", split),):
        b, Counted.looks = a[:], 0
        print(f"{name}: 0 ns after 0 looks:", *(c.value for c in b))
        way(b, 0, 7, lambda b, i, j: print(f"{LOOK * Counted.looks:5} ns after {Counted.looks:2} looks, places {i} and {j}:", *(c.value for c in b)))
    b, Counted.looks, lo, hi, k = a[:], 0, 0, 7, 3
    print("the fourth smallest, with two hands:")
    while True:
        m = split(b, lo, hi)
        print(f"{LOOK * Counted.looks:5} ns after {Counted.looks:2} looks, places {lo} to {hi} split, place {m} is final:", *(c.value for c in b))
        if m == k:
            break
        lo, hi = (lo, m - 1) if k < m else (m + 1, hi)
    assert b[k].value == 4


WORDS = {"school": school, "inputs": inputs, "average": average, "worst": worst, "depth": depth, "select": select_table,
         "killer": killer, "insurance": insurance, "slow": slow}
if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in WORDS:
        sys.exit("one of: " + " ".join(WORDS))
    WORDS[sys.argv[1]]()
