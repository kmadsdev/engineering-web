# How much of a shared wire of 10 Mbit/s is left for frames when everybody always wants to send. Run: python3 share.py
import random
SLOT = 512                                        # bits

def formula(bits, stations):
    """Metcalfe and Boggs, 1976: each station tries with probability 1/Q in every slot."""
    a = (1 - 1 / stations) ** (stations - 1)
    return bits / (bits + SLOT * (1 - a) / a)

def simulate(bits, stations, rounds=3000, seed=1):
    """The real rule: after the nth collision wait 0 to 2^n - 1 slots, n at most 10, 16 tries.
    Returns the share, and the longest row of frames that one station sent while others waited."""
    dice, ready, tries = random.Random(seed), [0.0] * stations, [0] * stations
    now = useful = sent = row = longest = 0
    last = None
    frame = bits / SLOT
    while sent < rounds:
        now = max(now, min(ready))
        start = [n for n in range(stations) if ready[n] <= now]
        if len(start) == 1:
            now, useful, sent = now + frame, useful + frame, sent + 1
            ready[start[0]], tries[start[0]] = now, 0
            row = row + 1 if start[0] == last else 1
            last, longest = start[0], max(longest, row)
        else:
            now += 1
            for n in start:
                tries[n] = tries[n] + 1 if tries[n] < 15 else 0      # the 16th failure: given up, next frame
                ready[n] = now + dice.randrange(2 ** min(tries[n], 10))
    return useful / now, longest

def mean(bits, stations):
    runs = [simulate(bits, stations, seed=s) for s in range(1, 6)]
    return sum(r[0] for r in runs) / 5, sorted(r[1] for r in runs)[2]

SIZES, COUNTS = (64, 512, 1518), (1, 2, 3, 5, 10, 20, 50, 100)
if __name__ == "__main__":
    print("stations " + "".join(f"  {s:5} bytes      " for s in SIZES))
    print("         " + "  formula   run  " * 3)
    for q in COUNTS:
        print(f"{q:8} " + "".join(f"   {formula(s * 8, q):6.1%} {mean(s * 8, q)[0]:6.1%} " for s in SIZES))
    for q in (2, 10, 100):
        print(f"{q} stations, 1,518 bytes: the longest row of frames from one station is {mean(1518 * 8, q)[1]} of 3,000 (middle of 5 runs)")
    a = 0.99 ** 99
    print(f"By hand, 100 stations, 64 bytes: A = 0.99^99 = {a:.3f}, waiting (1 - A) / A = {(1 - a) / a:.2f} slots, share 1 / (1 + {(1 - a) / a:.2f}) = {1 / (1 + (1 - a) / a):.1%}")
    assert abs(formula(512, 100) - 1 / (1 + (1 - a) / a)) < 1e-12
