# Step 2: Mare's logbook. One month of orders, one line each, and one target read from it. Run: python3 step2.py
import math, random

STATIONS = {"balancer": (1, 3), "checkout": (20, 35), "stock": (20, 50), "payment": (160, 225), "commit": (5, 15)}
def order_ms(rnd, extra=0.0, hill=False):                          # one order: median and p99 of each station, in ms
    return extra + 2840 * hill + sum(m * math.exp(rnd.gauss(0, 1) * math.log(p / m) / 2.326) for m, p in STATIONS.values())

EACH = 750                                                         # one line stands for 750 of the 30 M orders
def month(days=30, outage=(14, 20 * 60 + 31, 14)):                 # on day 14 at 20:31, for 14 minutes
    rnd, due, lines = random.Random(7), 0.0, []
    for minute in range(days * 1440):
        day, now = minute // 1440 + 1, minute % 1440
        due += 1e6 / 1440 * (4 if now // 60 == 20 else 20 / 23) / EACH      # from 20:00 to 21:00 four times the average
        while due >= 1:
            due, n = due - 1, len(lines) + 1
            down = day == outage[0] and outage[1] <= now < outage[1] + outage[2]
            hill = n % 250 == 0                                    # 0.4 % pay with a card of a small, slow bank
            ms, bank = order_ms(rnd, hill=hill), "hill" if hill else "town"
            status = 503 if down else 201
            lines.append(f"2026-11-{day:02d}T{now // 60:02d}:{now % 60:02d}Z POST /orders {status} {ms / 1000:.3f} {bank} {n}")
    return lines

def read(lines):                                                   # -> (status, ms, bank, order number)
    return [(int(f[3]), float(f[4]) * 1000, f[5], int(f[6])) for f in map(str.split, lines)]

def percentile(values, p):                                         # the smallest value that p of 100 don't exceed
    return sorted(values)[math.ceil(len(values) * p / 100) - 1]

if __name__ == "__main__":
    lines = month()
    print(f"{len(lines):,} lines, for example\n{lines[0]}\n{lines[249]}")
    ms = [r[1] for r in read(lines) if r[0] == 201]
    print(f"99 of 100 orders within {percentile(ms, 99):.0f} ms, target 300")
