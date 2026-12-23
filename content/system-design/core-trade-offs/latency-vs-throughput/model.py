# The tables of Level 2, with the sums that the text works out by hand. Run: python3 model.py batch | limits | flight | split | evening
import sys
F, V, RATE, TRIP = 0.001, 0.00002, 5000, 0.0006
def close(a, b, by=0.01): assert abs(a - b) <= by * abs(b), (a, b)

def batch():
    print("rows    batch ms   per row us   most rows/s   busy at 5,000/s   first row waits ms   and is safe after ms")
    for n in 1, 5, 6, 25, 50, 100, 450, 1000:
        t = F + n * V; wait = (n - 1) / RATE
        print(f"{n:4} {1e3 * t:11.2f} {1e6 * t / n:12.1f} {n / t:13,.0f} {100 * RATE * t / n:15.1f} % {1e3 * wait:20.1f} {1e3 * (wait + t):22.1f}")
    close(F / V, 50); close(50 / (F + 50 * V), 0.5 / V); close(450 / (F + 450 * V), 0.9 / V)
    close(25 * V + F + TRIP, .0021); close(RATE * .0021 / 25, .42); close(RATE * (F + TRIP) / (1 - RATE * V), 8.89)      # with the way: 25 rows, and the least that keep up
    close(RATE * F / (1 - RATE * V), 5.56)                      # n = rate x (F + nV): the smallest batch that keeps up

def limits(size=1000):
    print("rows/s   time limit ms   rows in a batch   ended by   batches/s   busy")
    for rate, limit in (2, .005), (5000, .005), (40000, .005), (40000, .025):
        n = max(1, min(size, round(rate * limit)))
        print(f"{rate:6,} {1e3 * limit:15.0f} {n:17,}   {'both' if n == size else 'time':8} {rate / n:11,.0f} {100 * rate / n * (F + n * V):6.1f} %")
    close((size - 1) / 2, 499.5)                                # 2 rows/s and no time limit: seconds for the first row

def flight():
    print("in flight   rows/s   one row takes ms")
    for k in 1, 2, 4, 8, 16, 31, 62, 124:
        rate = min(k / (TRIP + V), 1 / V)
        print(f"{k:9} {rate:8,.0f} {1e3 * k / rate:14.2f}")
    close((TRIP + V) / V, 31); close(1 / (TRIP + F + V), 617)

def split(rows=2_000_000):
    print("rows per batch   flushes s   row work s   1 writer   4 writers   any number")
    for n in 25, 250, 1000:
        flush, work = rows / n * F, rows * V
        print(f"{n:14,} {flush:11.0f} {work:12.0f} {flush + work:8.0f} s {flush + work / 4:9.0f} s {flush:10.0f} s")
    close(120 / 90, 1.33); close(42 / 12, 3.5)

def evening(ride=200, door=2 / 3, limit=100):                   # the table under the slow motion, in ms of the toy
    alone, first = 8 * (ride + door) - 140, limit + ride + 3 * door
    print(f"each alone: Pilar {ride + door:.0f}, last of the family {alone:.0f}")
    print(f"full or {limit} ms: Pilar {first:.0f}, family {first + ride + 5 * door - 140:.0f}, with two in flight {limit + ride + 5 * door:.0f}")
    second = 2 * ride + 8 * door; print(f"take what's there: Pilar {ride + door:.0f}, Enzo {second - 40:.0f}, family {second - 140:.0f}")
    close(second - 140, 265, .002); close(alone, 1465, .001); close(first, 302, .001); close(first + 203.3 - 140, 365, .002)

if __name__ == "__main__": {"batch": batch, "limits": limits, "flight": flight, "split": split, "evening": evening}[(sys.argv + ["batch"])[1]]()
