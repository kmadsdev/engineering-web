# The sums of the page: chains, one shared pipeline, the invoice. Run: python3 sizing.py chain|pipeline|invoice|scaling
import math, random, sys
MONTH = 30 * 24 * 60                                        # minutes
RELEASE, FIX, BAD, WEEK, PER_TEAM = 30, 120, 0.05, 2400, 10 # min per release, min lost by a bad one, share of bad ones, working min per week, changes per team

def chain(n, one=0.999): return one ** n

def train(size):                                            # mean and mean square of the time that a train of `size` changes takes
    p = 1 - (1 - BAD) ** size
    return RELEASE + p * FIX, (1 - p) * RELEASE ** 2 + p * (RELEASE + FIX) ** 2
def capacity(size): return WEEK / train(size)[0] * size     # changes per week
def wait(changes):                                          # Pollaczek-Khinchine: mean wait before one-change releases begin
    mean, square = train(1); rate = changes / WEEK
    return math.inf if rate * mean >= 1 else rate * square / (2 * (1 - rate * mean))
def simulate(changes, size, weeks=6000, seed=1):
    rng = random.Random(seed); t = 0; arrivals = []
    while t < weeks * WEEK: t += rng.expovariate(changes / WEEK); arrivals.append(t)
    free, i, total = 0, 0, 0
    while i < len(arrivals):
        start = max(free, arrivals[i]); j = i
        while j < len(arrivals) and j - i < size and arrivals[j] <= start: total += start - arrivals[j]; j += 1
        bad = rng.random() < 1 - (1 - BAD) ** (j - i)
        free, i = start + RELEASE + bad * FIX, j
    return total / len(arrivals)

CARE, PLATFORM = 4, {1: 0, 4: 2, 12: 3}                     # hours per service and week, people for the shared part
def people(services): return services * CARE / 40 + PLATFORM[services]

assert abs(chain(7) - 0.99302) < 1e-5 and round((1 - chain(7)) * MONTH) == 301
assert abs(train(1)[0] - 36) < 1e-9 and abs(train(1)[1] - 1980) < 1e-6 and abs(wait(60) - 247.5) < 0.01 and abs(wait(5) - 2.2) < 0.05
assert abs(people(12) - 4.2) < 1e-9 and round(capacity(4)) == 184

if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "chain"
    if what == "chain":
        print("services    99 %   99.9 %  99.99 %   minutes a month at 99.9 %")
        for n in (1, 4, 7, 12, 30): print(f"{n:8} {chain(n, .99):7.2%} {chain(n):8.3%} {chain(n, .9999):8.3%} {(1 - chain(n)) * MONTH:8.0f}")
    if what == "pipeline":
        print(f"one change per release: {capacity(1):.0f} a week fit. Trains of 4: {capacity(4):.0f}")
        print("teams  changes  busy   wait, formula  simulated   trains of up to 4")
        for n in (1, 3, 5, 6, 7, 12, 18):
            c = n * PER_TEAM; w = wait(c); fits = math.isfinite(w)
            print(f"{n:5} {c:8} {c * 36 / WEEK:5.0%} " + (f"{w:10.0f} min {simulate(c, 1):6.0f} min" if fits else f"{'no end':>14} {'no end':>10}")
                  + f" {simulate(c, 4):12.0f} min")
        print(f"a pipeline per service: {PER_TEAM / 2:.0f} changes a week, {wait(5):.1f} min")
    if what == "invoice":
        print("services  pairs  people   of 8   of 40  of 200")
        for n in (1, 4, 12): print(f"{n:8} {n * (n - 1) // 2:6} {people(n):7.1f} {people(n) / 8:6.1%} {people(n) / 40:7.1%} {people(n) / 200:7.1%}")
    if what == "scaling":
        print(f"search inside every copy: 40 x 12 GB = {40 * 12} GB. As a service: 6 x 12 GB = {6 * 12} GB")
