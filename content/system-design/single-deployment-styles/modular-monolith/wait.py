# How long a finished change waits for the one release, with all tests or only those of the affected modules. Run: python3 wait.py
# Model of the sister page Monolith (set): 40 h a week, 1.5 changes per engineer and week, one at a time, 5 % are bad and cost 120 min more.
from pairs import AFTER, tested

WEEK, REST, TESTS, BAD, REPAIR = 40 * 60, 12, 18, 0.05, 120         # REST: build 4 min, new version on 4 servers 8
ALL = [REST + TESTS]                                                # every change runs all tests: 30 min
AFFECTED = [REST + TESTS / 9 * n for n in tested(AFTER)]            # 2 min per module, each module changes equally often

def service(releases):
    mean = sum(r + BAD * REPAIR for r in releases) / len(releases)
    square = sum((1 - BAD) * r * r + BAD * (r + REPAIR) ** 2 for r in releases) / len(releases)
    return mean, square

def wait(engineers, releases):
    """minutes in line (Pollaczek-Khinchine), None if more arrives than fits"""
    mean, square = service(releases)
    rate = engineers * 1.5 / WEEK
    return rate * square / (2 * (1 - rate * mean)) if rate * mean < 1 else None

assert service(ALL) == (36, 1980)
assert abs(wait(26, ALL) - 0.01625 * 1980 / (2 * (1 - 0.585))) < 1e-9       # by hand
if __name__ == "__main__":
    print(f"a release takes {ALL[0]} min with all tests, {sum(AFFECTED) / 9:.1f} min on average with the affected ones ({min(AFFECTED):.0f} to {max(AFFECTED):.0f})")
    print("engineers   all tests   affected only")
    for engineers in (14, 26, 40, 60, 80):
        print(f"{engineers:9}" + "".join(f"{w:8.0f} min" if w is not None else "    too many" for w in (wait(engineers, ALL), wait(engineers, AFFECTED))))
    for name, releases in (("all tests", ALL), ("affected only", AFFECTED)):
        week = WEEK / service(releases)[0]
        print(f"{name}: {week:.0f} changes a week fit, that's {week / 1.5:.0f} engineers")
