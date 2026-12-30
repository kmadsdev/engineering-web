# The sums behind the graphs of this page, each with a simulation. Run: python3 sums.py
import math, random
random.seed(14)

def asked(rate, life):                          # requests per second that still reach the origin
    return rate / (1 + rate * life)             # one fetch, then rate x life answers from the copy

def asked_simulated(rate, life):
    now = until = 0.0; n = 0; fetches = max(20, min(20000, int(3e6 / (1 + rate * life))))
    while n < fetches:
        now += random.expovariate(rate)
        if now >= until: n, until = n + 1, now + life
    return n / now

def clash(per_hour, open_seconds):              # somebody else saves while my form is open
    return 1 - math.exp(-per_hour / 3600 * open_seconds)

def clash_simulated(per_hour, open_seconds, forms=200000):
    return sum(random.expovariate(per_hour / 3600) < open_seconds for _ in range(forms)) / forms

def logins(instances=6):                        # lost logins per client that starts on instance 1, 2, ...
    seen = []
    for _ in range(instances): seen.insert(0, 1 + sum(seen) / (instances - 1))
    return seen

LIVES = [0, 1, 5, 10, 60, 300, 3600]
OPEN = [1, 5, 10, 26, 30, 60, 120, 300]
if __name__ == "__main__":
    print("max-age   50 per second            1 per minute            (requests per minute that reach the origin)")
    for life in LIVES:
        row = [(60 * asked(r, life), 60 * asked_simulated(r, life)) for r in (50, 1 / 60)]
        print(f"{life:5} s " + "".join(f"{a:12.4f} (sim. {b:9.4f})" for a, b in row), f"  saved: {1 - row[0][0] / 3000:.2%}, {1 - row[1][0]:.2%}")
    print("\nform open   1 save/hour   12 saves/hour   60 saves/hour   (chance that another save falls in between)")
    for t in OPEN:
        print(f"{t:6} s " + "".join(f"{clash(n, t):10.2%} (sim. {clash_simulated(n, t):6.2%})" for n in (1, 12, 60)))
    print("\nlogins per client by first instance:", " ".join(f"{x:.3f}" for x in logins()), f"mean {sum(logins()) / 6:.3f}")
    assert abs(60 * asked(50, 60) - 60 * 50 / 3001) < 1e-9 and round(60 * 50 / 3001, 2) == 1.00
    assert round(1 - math.exp(-60 / 3600 * 30), 3) == 0.393          # 60 saves an hour, 30 s: 0.5 expected
    assert round(sum(logins()) / 6, 3) == 1.655 and round(12000 * sum(logins()) / 6) == 19860
    assert 560 - 240 == 320 and 3 + 24 + 38 + 28 == 93
