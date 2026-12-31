# The answers of the exercises. Run: python3 answers.py 1     (or 2, 3, 4)
import random
import sys
from step2 import Lane


def one():
    window, trip = 65_536, 0.030
    print(f"window / round trip = {window * 8 / trip / 1e6:.1f} Mbit/s, the line has 50")
    print(f"needed: 50 Mbit/s x 30 ms = {50e6 / 8 * trip:,.0f} bytes")


def two():
    print(f"256 KB at 2 Mbit/s: {256_000 * 8 / 2e6 * 1000:,.0f} ms")
    print(f"for 50 ms: {2e6 / 8 * 0.050:,.0f} bytes, or {2e6 / 8 * 0.050 / 1500:.0f} full packets")


def three():
    for name, even, in_bytes in (("even upload,   places for packets", True, False), ("random upload, places for packets", False, False),
                                 ("even upload,   room for bytes", True, True)):
        dice, now, events = random.Random(1), 0.0, []
        for _ in range(100_000):                    # ms. 1.2 ms per packet fit, and 10 % more come
            now += 1.2 / 1.1 if even else dice.expovariate(1.1 / 1.2)
            events.append((now, "upload", 1))
        events += [(dice.uniform(1000, 100_000), "ping", 0.04) for _ in range(500)]
        line, count = Lane(1.2, 20, room=20), {"upload": [0, 0], "ping": [0, 0]}
        for now, who, size in sorted(events):
            line.room = 20 - size if in_bytes else 20       # in bytes, a packet has to fit in whole
            count[who][0] += 1
            count[who][1] += line.send(now, size) is None
        print(name + ": " + ", ".join(f"{lost / sent:.1%} of the {who}" for who, (sent, lost) in count.items()) + " lost")


def four():
    for terabytes in (10, 100):
        size = terabytes * 8e12
        print(f"{terabytes} TB: {size / 941e6 / 3600:.0f} h over the line, a suitcase that needs 24 h carries {size / 86_400 / 1e9:.1f} Gbit/s")


if __name__ == "__main__":
    answers = {"1": one, "2": two, "3": three, "4": four}
    if len(sys.argv) != 2 or sys.argv[1] not in answers:
        sys.exit("Which exercise? python3 answers.py 1 (or 2, 3, 4)")
    answers[sys.argv[1]]()
