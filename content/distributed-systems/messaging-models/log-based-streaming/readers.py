# How late is a click with N readers of 64 partitions? Each click takes 2 ms. Run: python3 readers.py
import math, random
PARTS, WORK = 64, 0.002
AVERAGE, PEAK = 1e9 / 86_400 / PARTS, 1e10 / 86_400 / PARTS     # clicks per second in one partition

def busiest(readers):                                     # partitions of the reader that has the most
    return math.ceil(PARTS / min(readers, PARTS))

def delay(readers, rate, after=3600):
    """Seconds from the click to the end of its work at the busiest reader, one hour after the start."""
    arrive = busiest(readers) * rate
    load = arrive * WORK
    if load < 1:                                          # random arrivals, equal work, one after the other (M/D/1)
        return load, WORK + load * WORK / (2 * (1 - load))
    return load, (load - 1) * after                       # behind by (arrive - 500) * after clicks, at 500 a second

def simulated(load, clicks=400_000):                      # the same with random gaps, to test the formula
    rng, t, free, total = random.Random(1), 0.0, 0.0, 0.0
    for _ in range(clicks):
        t += rng.expovariate(load / WORK)
        free = max(t, free) + WORK
        total += free - t
    return total / clicks

if __name__ == "__main__":
    print("readers  partitions of the busiest  busy   delay on average   at the yearly peak")
    for n in (1, 16, 22, 24, 31, 32, 48, 63, 64, 65):
        load, d = delay(n, AVERAGE)
        show = "%.1f ms" % (d * 1000) if load < 1 else "%.0f s and growing" % d
        print("%7d  %25d  %3.0f %%  %17s  %17.0f s" % (n, busiest(n), 100 * load, show, delay(n, PEAK)[1]))
    for n in (32, 64):
        load, d = delay(n, AVERAGE)
        assert abs(simulated(load) / d - 1) < 0.02
    assert abs(delay(64, AVERAGE)[1] * 1000 - 2.567) < 0.001
