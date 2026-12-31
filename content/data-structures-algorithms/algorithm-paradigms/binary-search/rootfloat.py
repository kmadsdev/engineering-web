# Halving between two decimal numbers: when is it finished?
import math
def halve(n, done):
    lo, hi, steps = 0.0, float(n), 0
    while not done(lo, hi) and steps < 10_000:
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if mid * mid > n else (mid, hi)
        steps += 1
    return lo, hi, steps
N = 2_000_000
lo, hi, steps = halve(N, lambda lo, hi: hi - lo < 1e-15)
print(f"until the gap is below 1e-15: {steps:,} steps and not finished, gap {hi - lo:.2e}")
lo, hi, steps = halve(N, lambda lo, hi: (lo + hi) / 2 in (lo, hi))
print(f"until nothing lies between:   {steps} steps, {lo!r} and {hi!r}")
assert hi == math.nextafter(lo, math.inf) if hasattr(math, "nextafter") else True
