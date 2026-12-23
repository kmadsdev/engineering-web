"""Step 4: the bill of one hour. The promise is money, and the largest discount gets it first."""
import sys
from step3 import OFF, PRICE, RATE, load

PROMISE = 7500 * RATE                      # $259.20, due every hour


def usage(hour):
    """name, dollars at list price in this hour, discount under the promise"""
    return [("functions", 10.00, 0.15), ("machines", load(hour) * PRICE, OFF), ("containers", 30.00, 0.20)]


def bill(rows, promise):
    """Lines (name, promise used, list price paid), and what is left of the promise."""
    lines = []
    for name, dollars, off in sorted(rows, key=lambda row: (-row[2], row[1])):
        taken = min(promise, dollars * (1 - off))
        lines.append((name, off, taken, max(0.0, dollars - taken / (1 - off))))
        promise -= taken
    return lines, promise


if __name__ == "__main__":
    hour = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    rows = usage(hour)
    lines, left = bill(rows, PROMISE)
    print(f"{hour:02}:00  promise {PROMISE:.2f}")
    for name, off, taken, rest in lines:
        PROMISE -= taken
        print(f"  {name:10} {off:4.0%} off   promise pays {taken:7.2f}, left {PROMISE:7.2f}   at list price {rest:7.2f}")
    paid = 7500 * RATE + sum(line[3] for line in lines)
    print(f"  lost with the end of the hour {left:.2f}")
    print(f"  the hour costs {paid:.2f}, without a promise {sum(row[1] for row in rows):.2f}")
