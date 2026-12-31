# One TCP flow limited by loss alone, for three distances. One step of the simulation = one round trip.
# Run: python3 loss_limit.py
import random
from math import sqrt

MSS, LINE = 1460, 941.0                     # bytes per packet, Mbit/s of data that the line can carry


def formula(kind, loss, trip):
    """Average window in packets. Reno: Mathis 1997. CUBIC: RFC 9438, never below what Reno gets."""
    reno = sqrt(1.5 / loss)
    cubic = (0.4 * 3.7 / (4 * 0.3)) ** 0.25 * (trip / loss) ** 0.75
    return reno if kind == "Reno" else max(reno, cubic)


def simulate(kind, loss, trip, burst=1, rounds=100_000):
    """The same with dice. Losses come in groups of `burst`, same share of packets."""
    dice = random.Random(11)
    window = peak = reno = 10.0
    since, total = 0.0, 0
    for _ in range(rounds):
        packets = int(window)
        total += packets
        if dice.random() < 1 - (1 - loss / burst) ** packets:       # at least one loss
            shrinking = kind == "CUBIC" and window < peak           # fast convergence, RFC 9438 section 4.7
            peak, since = window * (0.85 if shrinking else 1), 0.0
            window = max(2.0, window * (0.5 if kind == "Reno" else 0.7))
            reno = window
        elif kind == "Reno":
            window += 1
        else:                                                       # C = 0.4, beta = 0.7
            since += trip
            reno += 3 * 0.3 / 1.7
            window = max(reno, 0.4 * (since - (peak * 0.3 / 0.4) ** (1 / 3)) ** 3 + peak)
    return total / rounds


def mbit(window, trip):
    return min(LINE, window * MSS * 8 / trip / 1e6)


if __name__ == "__main__":
    print("CUBIC, Mbit/s by the formula (with dice)")
    print("   loss          200 ms           100 ms            10 ms")
    for loss in (0.0001, 0.001, 0.01):
        cells = [f"{mbit(formula('CUBIC', loss, t), t):6.1f} ({mbit(simulate('CUBIC', loss, t), t):6.1f})" for t in (0.2, 0.1, 0.01)]
        print(f"{loss:7.2%} " + "  ".join(cells))
    print("\n200 ms, 0.1 % loss    packets in flight     Mbit/s   100 MB take")
    for kind in ("Reno", "CUBIC"):
        for burst in (1, 10):
            window = formula(kind, 0.001 / burst, 0.2)
            name = kind + (", one by one" if burst == 1 else ", ten at once")
            print(f"{name:20} {window:8.1f} ({simulate(kind, 0.001, 0.2, burst):5.1f}) {mbit(window, 0.2):12.1f} {800 / mbit(window, 0.2):10.0f} s")
    print(f"\n200 ms, 1 % loss: CUBIC gets {mbit(formula('CUBIC', 0.01, 0.2), 0.2):.2f} Mbit/s, so 100 MB take {800 / mbit(formula('CUBIC', 0.01, 0.2), 0.2) / 60:.0f} minutes")
