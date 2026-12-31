# When do two of n keys share a hash? Formula, and a trial with 16 bits. Run: python3 birthday.py
import math, random
def pairs(n, bits): return n * (n - 1) / 2 / 2**bits                # expected number of pairs with one hash
def chance(n, bits): return -math.expm1(-pairs(n, bits))            # at least one such pair
def half(bits): return math.sqrt(2 * math.log(2) * 2**bits)         # keys for a chance of one half
def trial(n, bits, runs=20_000):
    random.seed(1)
    return sum(len({random.getrandbits(bits) for _ in range(n)}) < n for _ in range(runs)) / runs
if __name__ == "__main__":
    print("bits     keys for a chance of 1/2     pairs among 1 million     chance among 1 billion")
    show = lambda v: f"{v:,.1f}" if v >= 1 else f"{v:.1e}"
    for b in (16, 32, 64, 128): print(f"{b:4} {half(b):28,.0f} {show(pairs(10**6, b)):>25} {show(chance(10**9, b)):>26}")
    print(f"16 bits, 302 keys: formula {chance(302, 16):.3f}, counted {trial(302, 16):.3f}")
    print(f"32 bits, 1 million keys: {pairs(10**6, 32):.1f} pairs. 64 bits, 1 billion keys: {chance(10**9, 64):.2%}")
