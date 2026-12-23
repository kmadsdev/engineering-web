# How long a tray should be, and how long it takes to fill them again. Run: python3 trays.py length | rebuild
import math, random, sys
PEOPLE, MEAN, SIGMA = 50e6, 40, 1.5             # new notes a day: a few people get very many (lognormal, a model)
MU = math.log(MEAN) - SIGMA ** 2 / 2
def share(length, days):                        # people whose tray reaches back that many days
    return 0.5 + 0.5 * math.erf((math.log(length / days) - MU) / SIGMA / math.sqrt(2))
def mean_filled(length, days, people=200_000, seed=7):     # notes per tray if older ones are thrown away
    r = random.Random(seed)
    return sum(min(length, days * r.lognormvariate(MU, SIGMA)) for _ in range(people)) / people

def refill(speed=10_000, opens=17_000):         # all trays are gone in the evening
    missing, t, rows = PEOPLE, 0, []
    while missing > 0.01 * PEOPLE:
        ask = opens * missing / PEOPLE          # openings per second that find no tray
        rows.append((t, max(0, ask - speed) / opens, missing / PEOPLE))
        missing -= min(ask, speed); t += 1
    return rows

if __name__ == "__main__":
    if sys.argv[1] == "length":
        print(f"half of the people get fewer than {math.exp(MU):.0f} new notes a day")
        print("notes   memory   reaches back 3 days for")
        r = random.Random(1); sample = [r.lognormvariate(MU, SIGMA) for _ in range(200_000)]
        for n in (50, 100, 200, 400, 800, 1600, 3200):
            sim = sum(3 * x <= n for x in sample) / len(sample)
            assert abs(sim - share(n, 3)) < 0.005           # the simulation agrees with the formula
            print(f"{n:5,}  {n * 16 * PEOPLE / 1e9:5,.0f} GB   {share(n, 3) * 100:5.1f} %")
        m = mean_filled(800, 7)
        print(f"800 at most and 7 days at most: {m:.0f} notes on average = {m * 16 * PEOPLE / 1e9:.0f} GB")
    else:
        rows = refill()
        print("minute   opens refused   trays missing")
        for t, no, gone in rows:
            if t in (0, 600, 1200, 1800, 2400, 3600): print(f"{t // 60:4}     {no * 100:5.1f} %         {gone * 100:5.1f} %")
        end = next(t for t, no, gone in rows if no == 0)
        by_hand = PEOPLE * (1 - 10 / 17) / 10_000
        assert abs(end - by_hand) < 2
        print(f"nobody is refused after {end / 60:.0f} minutes, 99 % of the trays are back after {rows[-1][0] / 60:.0f}")
        print(f"one of 27 servers without a copy: {17_000 / 27:,.0f} openings/s without a tray, all served")
