# The tables and the graph of the page: what a loss costs one connection, six connections and streams.
# Run: python3 compare.py rates      (average over 10,000 pages for each loss rate, from 1 percent on 2,000. About 15 seconds)
#      python3 compare.py order      (every possible place of one lost packet, and of ten in a row)
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step1 import ONE_WAY, PACE, PICTURES, TOTAL, hand_out, picture
from step2 import DESIGNS, arrivals, done
from step3 import average, later

RATES = [0.01, 0.03, 0.1, 0.3, 1, 2]                  # percent
in_turn = picture                                     # 1 2 3 4 5 6 1 2 3 ...
one_by_one = lambda n: (n - 1) // (TOTAL // PICTURES) + 1     # 1 1 1 ... 2 2 2 ...


def rates():
    # By hand for one connection: packet k is there again at 0.5 k + 301.5 ms, and the mean picture is complete at 308.75.
    single = [sum(later({k: 0}, "one connection")) / 6 for k in range(1, TOTAL + 1)]
    assert single[199] == 0.5 * 200 + 301.5 - 308.75
    print(f"one lost packet, mean of all {TOTAL} places and all six pictures (ms later):")
    for name in DESIGNS:
        print(f"  {name:16} {sum(sum(later({k: 0}, name)) for k in range(1, TOTAL + 1)) / 6 / TOTAL:5.1f}")
    print("loss      pages with     a picture is late by (ms)")
    print("rate      a loss         one connection   six connections   streams")
    for percent in RATES:
        p = percent / 100
        ms = average(p, pages=10000 if percent < 1 else 2000)
        print(f"{percent:4} %    {1 - (1 - p) ** TOTAL:6.1%} {ms['one connection']:18.1f} {ms['six connections']:17.1f} {ms['streams']:9.1f}")
        if percent == 0.01:                           # so rare that two losses on one page hardly count
            assert abs(ms["one connection"] / (p * sum(single)) - 1) < 0.15


def order():
    print("                                    one connection             streams")
    print("the packets of      lost            pictures  each later       pictures  each later   complete at")
    for name, content in (("six in turn", in_turn), ("one after another", one_by_one)):
        clean = done({n: n * PACE + ONE_WAY for n in range(1, TOTAL + 1)}, content)
        for length in (1, 10):
            row = []
            for line in (lambda n: 0, content):
                hit = late = when = 0
                places = range(1, TOTAL - length + 2)
                for k in places:
                    times = done(hand_out(arrivals(set(range(k, k + length)), lambda n: 0), line), content)
                    extra = [a - b for a, b in zip(times, clean)]
                    hit += sum(e > 0 for e in extra) / len(places)
                    late += sum(extra) / 6 / len(places)
                    when += sum(times) / 6 / len(places)
                row.append((hit, late, when))
            print(f"{name:19} {length:2} in a row  {row[0][0]:9.1f} {row[0][1]:8.0f} ms {row[1][0]:14.1f} {row[1][1]:8.0f} ms"
                  f" {row[1][2]:9.0f} ms")


if __name__ == "__main__":
    {"rates": rates, "order": order}.get(sys.argv[1] if len(sys.argv) > 1 else "", lambda: sys.exit("rates or order?"))()
