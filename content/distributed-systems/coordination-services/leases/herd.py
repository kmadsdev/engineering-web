# herd.py: 10,000 leases are granted within one second, and each is renewed every 3 s.
# How many questions arrive in the busiest 100 ms? Even would be 333.
import random

HOLDERS, EVERY, WINDOW = 10_000, 3.0, 0.1


def phases(seconds, ppm, fuzz, rng):
    """All questions that arrive in the 3 s that begin `seconds` after the start."""
    out = []
    for _ in range(HOLDERS):
        t = rng.random()
        if fuzz:                                  # each pause is up to `fuzz` shorter
            while t < seconds + EVERY:
                if t >= seconds:
                    out.append(t - seconds)
                t += EVERY * (1 - fuzz * rng.random())
        else:                                     # only the clock's own speed moves it
            out.append((t + seconds * rng.uniform(-ppm, ppm) * 1e-6) % EVERY)
    return out


def busiest(ph):
    bins = [0] * round(EVERY / WINDOW)
    for t in ph:
        bins[min(int(t / WINDOW), len(bins) - 1)] += 1
    return max(bins)


if __name__ == "__main__":
    rng = random.Random(39)
    times = [(0, "start"), (60, "1 min"), (600, "10 min"), (3600, "1 h"), (7200, "2 h"), (21600, "6 h"), (86400, "24 h")]
    print("after    perfect   +-20 ppm   +-200 ppm   fuzz 10 %")
    for s, name in times:
        row = [busiest(phases(s, 0, 0, rng)), busiest(phases(s, 20, 0, rng)), busiest(phases(s, 200, 0, rng))]
        last = f"{busiest(phases(s, 0, .1, rng)):9,}" if s <= 600 else "        -"
        print(f"{name:<7} " + " ".join(f"{x:9,}" for x in row) + "   " + last)
