"""Step 3: let the meter name the class, and say when it doesn't know."""
import math
from step2 import every_pair, guests, measure, show

NAMES = [(0, 0.15, "constant or log n"), (0.85, 1.35, "n or n log n"), (1.85, 2.2, "n^2"), (2.85, 3.2, "n^3")]

def judge(rows):
    """Reads the exponent from the last four doublings: the ratio is 2 to the power of it."""
    slow = [spent for n, spent in rows if spent > 5e-4][-5:]
    if len(slow) < 5:
        return "too fast to judge: fewer than 5 sizes above 0.5 ms"
    powers = sorted(math.log2(b / a) for a, b in zip(slow, slow[1:]))
    low, high = powers[1:3]                # the smallest and the largest are left out
    if high - low > 0.5:
        return "no steady growth: exponents " + ", ".join(f"{p:.1f}" for p in powers)
    power = (low + high) / 2
    for low, high, name in NAMES:
        if low <= power <= high:
            return f"grows like {name} (exponent {power:.2f})"
    return f"exponent {power:.2f}, between the classes"

def meter(job, make=guests):
    rows = measure(job, make)
    show(rows[-5:])
    print(f"{job.__name__}: {judge(rows)}")
    return rows

assert judge([(n, 1e-6 * n) for n in (2000, 4000, 8000, 16000, 32000)]).startswith("grows like n or")
assert judge([(n, 1e-9 * n * n) for n in (2000, 4000, 8000, 16000, 32000)]).startswith("grows like n^2")
assert judge([(1, 1e-6), (2, 1e-6)]).startswith("too fast")

if __name__ == "__main__":
    meter(every_pair)

