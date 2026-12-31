"""How often does the gap bite? A busy evening at four gates, for gaps of different length.   Run: python3 gap.py
Set: each lane lets in a car every 8 to 12 seconds. Two cars get one spot if a second gate looks before the first has taken.
Left out: cars that leave in between, and a garage that gets full."""
import random

PER_LANE = 250_000


def looks(seed=107):
    """The moments at which a gate looks for a spot, for 4 gates in one list, in seconds."""
    dice, all_looks = random.Random(seed), []
    for lane in range(4):
        t = dice.uniform(0, 10)
        for _ in range(PER_LANE):
            all_looks.append(t)
            t += dice.uniform(8, 12)
    return sorted(all_looks)


if __name__ == "__main__":
    times = looks()
    print("gap        double spots per 1,000 cars   by hand    in 100 evenings with 500 cars")
    for gap in (1e-6, 0.001, 0.005, 0.02, 0.1, 1.0):
        double = sum(b - a < gap for a, b in zip(times, times[1:]))
        share = 1000 * double / len(times)
        by_hand = 1000 * (1 - (1 - gap / 10) ** 3)
        assert abs(share - by_hand) < 0.05 * by_hand + 0.03
        name = f"{gap:.0f} s" if gap >= 1 else f"{gap * 1000:g} ms"
        print(f"{name:11}{share:27.2f}{by_hand:10.4f}{by_hand * 50:33,.2f}")
