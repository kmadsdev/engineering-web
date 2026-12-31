# How long should a monitor wait before it calls a silent leader dead? python3 detection.py
# Set: 300 short silences a year in which nothing is broken (a busy network, a pause), half of them under 0.5 s, and a few
# much longer: lognormal, sigma 1. Two real deaths a year. After the verdict 5 s until the first write. Five questions, as on the page.
import math, random
PER_YEAR, MEDIAN, SIGMA, DEATHS, REST, MISSES = 300, 0.5, 1.0, 2, 5.0, 5

longer = lambda s: 0.5 * math.erfc(math.log(s / MEDIAN) / SIGMA / math.sqrt(2))          # share of silences longer than s
def fooled(patience, steps=2000):
    """Share of silences that swallow five questions in a row: none under 4 intervals, all from 5 on, in between by luck."""
    every = patience / MISSES
    return sum(longer(every * (MISSES - 1 + (i + 0.5) / steps)) for i in range(steps)) / steps
def played(patience, years=2000):
    dice, every, n = random.Random(54), patience / MISSES, 0
    for _ in range(PER_YEAR * years):
        silence, first = MEDIAN * math.exp(SIGMA * dice.gauss(0, 1)), dice.random() * every    # first question that gets lost
        n += silence > first and math.floor((silence - first) / every) + 1 >= MISSES
    return n / years

if __name__ == "__main__":
    assert abs(longer(2) - 0.0828) < 0.0001             # by hand: ln(2 / 0.5) = 1.386, and 8.28 % of a bell curve lie above that
    print("patience | false takeovers a year  | seconds without a leader a year")
    print("       s | computed | played      | real deaths | false ones |   both")
    for p in (0.2, 0.5, 1, 2, 5, 8, 10, 20, 30, 60):
        false = PER_YEAR * fooled(p); real = DEATHS * (p * 1.1 + REST)      # the leader dies half an interval before a question, on average
        print(f"{p:>8} | {false:>8.2f} | {played(p):>8.2f}    | {real:>11.0f} | {false * REST:>10.0f} | {real + false * REST:>6.0f}")
