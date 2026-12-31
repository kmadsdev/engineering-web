# 43 seconds without the island: four rules get the same requests. Run: python3 cut.py [graph]
# 1,000 crossings with 40 seats. 200 requests/s, 1 in 10 books a seat, the rest ask how many are free.
# 40 % arrive on the island. The Sunday crossing has 3 seats left and gets 1 % of all requests.
import math, random, sys

RATE, CUT, BOOK, ISLAND, KEYS, HOT, RUNS = 200, 43, 0.10, 0.40, 1000, 0.01, 50
RULES = ["majority", "always answer", "held seats, 1", "held seats, half"]


def play(rule, seed, old_by_second=None):
    rnd = random.Random(seed)
    free = [3] + [rnd.randint(0, 40) for _ in range(KEYS - 1)]          # when the line breaks
    sold = [[0] * KEYS, [0] * KEYS]                                     # by side: 0 mainland, 1 island
    held = {"held seats, 1": lambda f: min(1, f // 2), "held seats, half": lambda f: f // 2}.get(rule)
    n = dict(all=0, island=0, answered=0, island_answered=0, old=0, booked=0)
    for i in range(RATE * CUT):
        side = int(rnd.random() < ISLAND)
        key = 0 if rnd.random() < HOT else rnd.randrange(1, KEYS)
        booking = rnd.random() < BOOK
        seen = free[key] - sold[side][key]                              # what this side's list says
        true = free[key] - sold[0][key] - sold[1][key]
        n["all"] += 1
        n["island"] += side
        if rule == "majority" and side == 1:
            continue                                                    # an error, or nothing at all
        if booking:
            if seen > 0:
                if held and sold[side][key] >= held(free[key]):
                    continue                                            # "not before the line is back"
                sold[side][key] += 1
                n["booked"] += 1
        else:
            old = seen != true
            n["old"] += old
            if old_by_second is not None and side == 1 and key:            # ordinary crossings only
                second = old_by_second.setdefault(i // RATE, [0, 0])
                second[0] += old
                second[1] += 1
        n["answered"] += 1
        n["island_answered"] += side
    over = [max(0, sold[0][k] + sold[1][k] - free[k]) for k in range(KEYS)]
    n["over_sunday"], n["over_rest"] = over[0], sum(over[1:])
    assert rule == "always answer" or sum(over) == 0
    assert rule != "majority" or n["old"] == 0
    return n


def mean_old(sales_per_second, t):
    """Share of old answers over the first t seconds, if the other side sells at random moments."""
    x = sales_per_second * t
    return 1 - (1 - math.exp(-x)) / x


if __name__ == "__main__":
    if sys.argv[1:] == ["graph"]:
        seconds = {}
        for seed in range(RUNS):
            play("always answer", seed, seconds)
        other = RATE * BOOK * (1 - ISLAND) * (1 - HOT) / (KEYS - 1)
        sunday = RATE * BOOK * (1 - ISLAND) * HOT
        print("second  old on the island, ordinary crossing  formula  Sunday's by formula")
        for s in sorted(seconds):
            t = s + 0.5
            print(f"{s + 1:6}  {seconds[s][0] / seconds[s][1]:36.1%}  {1 - math.exp(-other * t):7.1%}  {1 - math.exp(-sunday * t):19.1%}")
        sys.exit()
    print(f"mean of {RUNS} runs, {RATE * CUT:,} requests each, {ISLAND:.0%} of them on the island")
    print("rule              answered  on the island  old answers  seats booked  too many: Sunday  others")
    for rule in RULES:
        runs = [play(rule, seed) for seed in range(RUNS)]
        s = {k: sum(r[k] for r in runs) / RUNS for k in runs[0]}
        print(f"{rule:16} {s['answered'] / s['all']:9.1%} {s['island_answered'] / s['island']:14.1%} {s['old']:12,.0f}"
              f" {s['booked']:13,.0f} {s['over_sunday']:17.1f} {s['over_rest']:7.1f}")
    rate = RATE * BOOK * (1 - ISLAND)
    print(f"by hand: an ordinary crossing on the island, {mean_old(rate * (1 - HOT) / (KEYS - 1), CUT):.1%} old on average,"
          f" Sunday's {mean_old(rate * HOT, CUT):.1%}")
