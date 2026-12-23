"""The sums of the page about delay. Run: python3 lag.py friday | stock | lost | rebuild | friday-csv"""
import math, random, sys
ORDERS = 1_000_000 / 86400                                      # a day of Maré: 11.57 a second
EVENTS = 4                                                      # placed, paid, shipped, delivered
SHAPE = [(0, .6), (3, .2), (6, .3), (12, 1.5), (18, 4), (22, 4), (24, .6)]   # hour, times the daily average (set); 18 to 22 is the evening

def rate(hour, evening):                                        # events a second. evening: 4 = busiest of a week, 10 = Black Friday
    for (h0, y0), (h1, y1) in zip(SHAPE, SHAPE[1:]):
        if h0 <= hour <= h1: return (y0 + (y1 - y0) * (hour - h0) / (h1 - h0)) * evening / 4 * ORDERS * EVENTS

def day(evening, capacity, poll=0.5):                           # one step per second, 30 hours. Returns the delay of an event at each minute
    waiting, out = 0.0, []
    for s in range(30 * 3600):
        hour = s / 3600
        waiting = max(0.0, waiting + rate(hour % 24, evening if hour < 24 else 4) - capacity)
        if s % 60 == 0: out.append((hour, waiting, waiting / capacity if waiting else (1 + rate(hour % 24, evening) / capacity) * poll / 2))
    return out                                                  # on time: half a pause, and half of the round that stands before it

def friday():
    print(f"{'the evening from 18 to 22':32}{'arrive':>9}{'can do':>9}{'waiting at 22:00':>18}{'delay at 22:00':>16}{'caught up at':>14}")
    for name, evening, cap in (("busiest of a normal week", 4, 400), ("Black Friday", 10, 400), ("Black Friday, 100 in one commit", 10, 4000)):
        d = day(evening, cap)
        late = [h for h, w, _ in d if w > 0]
        end = f"{int(late[-1])}:{int(late[-1] * 60 % 60):02}" if late else "always"
        print(f"{name:32}{rate(20, evening):7.0f}/s{cap:7}/s{d[22 * 60][1]:18,.0f}{d[22 * 60][2]:14,.2f} s{end:>14}")
    by_hand = (ORDERS * 40 - 400) * 4 * 3600                    # the four hours alone
    assert abs(by_hand - 906_667) < 1
    print(f"by hand, the four hours alone: ({ORDERS * 40:.2f} - 400) x 14,400 s = {by_hand:,.0f} events, / 400 = {by_hand / 400 / 60:.0f} minutes")

def stock():                                                    # who would buy the last piece again, if the page decided from the board
    print("product 77, in 5 % of all orders     sold/s     board late by     sold in that time")
    for name, factor, late in (("busiest evening of a week", 4, day(4, 400)[22 * 60][2]), ("Black Friday, 100 in one commit", 10, day(10, 4000)[22 * 60][2]), ("Black Friday, one by one", 10, day(10, 400)[22 * 60][2])):
        r = ORDERS * factor * 0.05
        print(f"{name:35}{r:8.2f}{late:15,.2f} s{r * late:22,.1f}")

def lost(hours=20, every=1000, open_ms=100, poll=500):          # a number taken early and committed late
    rnd, r = random.Random(53), ORDERS * 4 * EVENTS
    t, ev = 0.0, []
    while t < hours * 3600e3:
        t += rnd.expovariate(r / 1000)
        ev.append((t, t + (open_ms if rnd.random() < 1 / every else 1)))         # (number taken, commit) in ms, in the order of the numbers
    slow, gone = [k for k, (a, b) in enumerate(ev) if b - a > 1], 0
    for k in slow:                                              # lost, if the projector asks between a later number's commit and this commit
        later = min((ev[j][1] for j in range(k + 1, min(k + 60, len(ev)))), default=1e18)
        gone += math.ceil(later / poll) * poll < ev[k][1]
    x = r / 1000 * open_ms
    share = open_ms / poll * (1 - (1 - math.exp(-x)) / x)
    print(f"{r:.0f} events/s, 1 in {every} stays open {open_ms} ms, the projector asks every {poll} ms")
    print(f"simulated: {len(slow):,} slow ones in {hours} hours, {gone:,} never read = {gone / len(slow):.0%} = {gone / hours:.0f} an hour")
    print(f"formula:   {open_ms}/{poll} x (1 - (1 - e^-{x:.1f}) / {x:.1f}) = {share:.0%} = {r / every * share * 3600:.0f} an hour")

def rebuild():
    n = 3 * 365 * 1_000_000                                     # three years, one row per order
    print("rows/s     days     orders placed meanwhile")
    for r in (500, 1000, 2000, 5000, 10000, 20000, 50000):
        print(f"{r:6,}{n / r / 86400:9.1f}{n / r / 86400 * 1e6:18,.0f}")
    days = n / 5000 / 86400
    late = days * 1e6 * EVENTS                                  # events that arrived while the copy ran
    print(f"copy at 5,000/s: {days:.2f} days, meanwhile {late / 1e6:.1f} M events, read at 4,000/s in {late / (4000 - ORDERS * EVENTS) / 60:.0f} minutes")
    assert round(1_095_000_000 / 5000 / 86400, 2) == 2.53 and round(2.5347 * 4, 1) == 10.1

if __name__ == "__main__":
    if sys.argv[1] == "friday-csv":
        for a, b, c in zip(day(4, 400), day(10, 400), day(10, 4000)):
            if round(a[0] * 60) % 10 == 0: print(f"{a[0]:.3f},{a[2]:.3f},{b[2]:.3f},{c[2]:.3f}")
    else: {"friday": friday, "stock": stock, "lost": lost, "rebuild": rebuild}[sys.argv[1]]()
