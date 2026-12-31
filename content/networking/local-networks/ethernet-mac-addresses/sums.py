# The other sums of the page. Run: python3 sums.py broadcast, names, cable or speeds
import math, sys

def broadcast():
    print("machines   mean/s   peak/s   peak in Mbit/s (84 bytes each)")
    for n in (10, 50, 254, 2456, 10_000):
        mean, peak = 89 / 2456 * n, 1150 / 2456 * n
        print(f"{n:8,} {mean:8,.1f} {peak:8,.0f} {peak * 84 * 8 / 1e6:10.2f}")

def names():
    print("machines   24 random bits   46 random bits")
    for n in (50, 1000, 10_000):
        a, b = (-math.expm1(-n * (n - 1) / 2 / 2 ** bits) for bits in (24, 46))
        print(f"{n:8,} {a:15.4%} {b:15.7%}")
    print(f"24 bits: {2 ** 24:,} names, 46 bits: {2 ** 46:,}, 48 bits: {2 ** 48:,}")

def cable():
    bits, rate = 1518 * 8, 1e9 / (1538 * 8)
    print(f"1 frame in 1,000 is lost: 1 wrong bit in {bits * 1000:,} = {1 / bits / 1000:.1e}, allowed 1.0e-10, {1 / bits / 1000 / 1e-10:,.0f} times as many")
    print(f"a good cable at the limit: 1 frame in {1 / (bits * 1e-10):,.0f} is lost")
    print(f"full load: {rate:,.0f} frames/s, about {rate / 1000:.0f} of them damaged")
    for name, rtt in (("printer in the office, 0.5 ms", 0.0005), ("Frankfurt, 200 ms", 0.2)):
        print(f"{name}: at most {1460 * 8 / rtt * 1.22 / math.sqrt(0.001) / 1e6:,.1f} Mbit/s for one connection")

def speeds():
    print("speed          1,518 bytes      64 bytes   512 bits   frames/s, smallest")
    for name, bps in (("10 Mbit/s", 1e7), ("100 Mbit/s", 1e8), ("1 Gbit/s", 1e9), ("10 Gbit/s", 1e10), ("25 Gbit/s", 2.5e10), ("100 Gbit/s", 1e11), ("400 Gbit/s", 4e11), ("800 Gbit/s", 8e11)):
        t = lambda b: (f"{b / bps * 1e6:,.2f} us" if b / bps >= 1e-6 else f"{b / bps * 1e9:,.2f} ns")
        print(f"{name:12} {t(1538 * 8):>13} {t(84 * 8):>13} {t(512):>10} {bps / 672:18,.0f}")

if __name__ == "__main__":
    todo = {"broadcast": broadcast, "names": names, "cable": cable, "speeds": speeds}
    if len(sys.argv) != 2 or sys.argv[1] not in todo:
        sys.exit("one of: " + ", ".join(todo))
    todo[sys.argv[1]]()
