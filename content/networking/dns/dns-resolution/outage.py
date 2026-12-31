# The register is dead. Who still gets an answer, and how many questions arrive? Run: python3 outage.py
import random

def answered(ttl, outage):
    """Share of all guests during the outage who are served from the notebook. Busy name: a note is always there,
    and its age at the start is anything from 0 to ttl."""
    return ttl / (2 * outage) if ttl <= outage else 1 - outage / (2 * ttl)

def count(ttl, outage, notebooks=20_000, seed=1):
    dice = random.Random(seed)
    return sum(min(dice.uniform(0, ttl), outage) for _ in range(notebooks)) / notebooks / outage

WAITS = (0.376, 0.752, 1.504)                    # three tries, the first as in Unbound, each wait doubled

def dead(rate, fail):
    """Questions a second for one name while nobody answers. Guests who come during the tries join the first one.
    Then the failure is remembered for a while, and then it takes 1 / rate until the next guest."""
    return len(WAITS) / (sum(WAITS) + fail + 1 / rate)

HOURS = 2                                        # how long nobody answers (set)
if __name__ == "__main__":
    print(f"outage of {HOURS:.2f} h:  served from the notebook (formula, count)")
    for ttl in (60, 300, 3600, 86400):
        f, c = answered(ttl, HOURS * 3600), count(ttl, HOURS * 3600)
        assert abs(f - c) < 0.01
        print(f"  good for {ttl:6} s  {f:6.1%}  {c:6.1%}")
    print("one name, asked 10 times a second, good for 300 s, 3 tries:")
    normal = 10 / (1 + 10 * 300)
    print(f"  while all is well:                 {normal:7.4f}/s")
    for words, now in [("each guest tries for himself", 10 * 3)] + [(f"joined, failure kept {f} s", dead(10, f)) for f in (0, 1, 5)]:
        print(f"  {words:33}  {now:7.4f}/s, {now / normal:5,.0f} times as many")
    print(f"a name asked once in 10 s: {dead(0.1, 0):.2f}/s, with the failure kept 5 s {dead(0.1, 5):.2f}/s")
