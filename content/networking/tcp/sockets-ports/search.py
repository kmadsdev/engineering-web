# How connect looks for a free port toward one destination: the search of Linux 6.18, as a model.
# Run: python3 search.py
import random
LOW, HIGH = 32768, 60999
HALF = (HIGH - LOW + 1) // 2                          # 14,116 even ports, 14,116 odd ones

class Search:
    def __init__(self, seed=1):
        self.used = [bytearray(HALF), bytearray(HALF)]
        self.rng = random.Random(seed)
        self.point = self.rng.randrange(HALF)         # hash of the destination plus the table of offsets

    def connect(self):
        for parity in 0, 1:
            half = self.used[parity]
            i = half.find(0, self.point)              # the first free one from here on, then from the start
            if i < 0: i = half.find(0, 0, self.point)
            if i >= 0:
                walked = (i - self.point) % HALF
                half[i] = 1
                self.point = (self.point + max(walked, self.rng.randrange(8)) + 1) % HALF
                return LOW + 2 * i + parity, parity * HALF + walked + 1
        return None, 2 * HALF

    def free(self, port): self.used[(port - LOW) % 2][(port - LOW) // 2] = 0

def curve():                                          # mean number of tries for every 2 % of the stock
    s, step, rows = Search(), 2 * HALF // 50, []
    for n in range(50):
        tries = [s.connect()[1] for _ in range(step)]
        rows.append((2 * n + 1, sum(tries) / step, max(tries)))
    return rows

if __name__ == "__main__":
    rows = curve()
    for fill, mean, most in rows:
        if fill in (1, 21, 41, 47, 49, 51, 71, 97, 99): print(f"{fill:>3} % in use  {mean:>10,.1f} tries on average  {most:>7,} at most")
    s = Search(); [s.connect() for _ in range(HALF)]
    port, tries = s.connect()
    print(f"after {HALF:,} connections: port {port} is {'odd' if port % 2 else 'even'}, {tries:,} tries")
    assert port % 2 == 1 and tries > HALF
