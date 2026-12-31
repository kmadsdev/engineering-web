# How long a packet waits in front of a line of 10 Mbit/s, with a small and a big buffer.
# Arrivals and sizes at random (M/M/1/K). Run: python3 queue_delay.py
import random

SERVICE = 1.2                               # ms that a packet of 1500 bytes takes at 10 Mbit/s


def formula(load, places):
    """Mean wait in ms of the packets that get in, and the share that doesn't. The packet on the line counts as a place."""
    if load == 1:
        full, inside = 1 / (places + 1), places / 2
    else:
        top = load ** (places + 1)
        full = (1 - load) * load ** places / (1 - top)
        inside = load / (1 - load) - (places + 1) * top / (1 - top)
    return (inside / (load * (1 - full)) - 1) * SERVICE, full


def simulate(load, places, packets=400_000):
    dice, now, ends, first, waits, lost = random.Random(2), 0.0, [], 0, [], 0
    for n in range(packets):
        now += dice.expovariate(load / SERVICE)
        while first < len(ends) and ends[first] <= now:
            first += 1
        if len(ends) - first >= places:
            lost += 1
            continue
        start = max(now, ends[-1] if ends else 0)
        ends.append(start + dice.expovariate(1 / SERVICE))
        if n > packets // 10:
            waits.append(start - now)
    return sum(waits) / len(waits), lost / packets


if __name__ == "__main__":
    print("load    buffer of 10 packets      buffer of 667 packets (1 MB)")
    for load in (0.5, 0.8, 0.9, 0.95, 0.99, 1.1, 1.2):
        (a, b), (c, d) = formula(load, 10), formula(load, 667)
        print(f"{load:4.0%} {a:7.1f} ms {b:6.1%} lost {c:15.1f} ms {d:6.1%} lost")
    for load, places in ((0.8, 667), (1.2, 10)):
        f, s = formula(load, places), simulate(load, places)
        assert abs(f[0] - s[0]) < 0.05 * f[0] and abs(f[1] - s[1]) < 0.01
        print(f"rolled with dice, {load:.0%} and {places} places: {s[0]:.1f} ms, {s[1]:.1%} lost")
