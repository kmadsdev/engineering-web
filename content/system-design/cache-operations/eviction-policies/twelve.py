# Twelve reads on four places, under three policies. Run: python3 twelve.py
# A and B are popular, C and D aren't. x1 to x3 belong to an export, E, F and G to a campaign that starts at noon.
BEFORE = "C D A A B B".split()
READS = [(0.0, "x1"), (0.2, "x2"), (0.4, "x3"), (3.0, "A"), (7.0, "B"), (20.0, "E"),
         (26.0, "F"), (31.0, "E"), (38.0, "G"), (44.0, "F"), (52.0, "G"), (59.0, "E")]    # ms after noon

class LRU:
    def __init__(self): self.q = []                        # oldest use first
    def read(self, k):
        hit = k in self.q
        if hit: self.q.remove(k)
        elif len(self.q) == 4: self.q.pop(0)
        self.q.append(k)
        return hit
    def show(self): return self.q

class LFU:
    def __init__(self, forgets=False): self.at, self.n, self.t, self.forgets = {}, {}, 0, forgets
    def read(self, k):
        self.t += 1
        self.n[k] = self.n.get(k, 0) + 1                   # counts also outlive the stay in the cache, unless it forgets
        hit = k in self.at
        if not hit and len(self.at) == 4:
            out = min(self.at, key=lambda b: (self.n[b], self.at[b]))
            del self.at[out]
            if self.forgets: del self.n[out]
        self.at[k] = self.t
        return hit
    def show(self): return [f"{k}:{self.n[k]}" for k in sorted(self.at, key=lambda b: (self.n[b], self.at[b]))]

class SIEVE:
    def __init__(self): self.q, self.dot, self.hand = [], {}, 0    # oldest arrival first, nobody ever moves
    def read(self, k):
        if k in self.q:
            self.dot[k] = True
            return True
        if len(self.q) == 4:
            while self.dot[self.q[self.hand]]:
                self.dot[self.q[self.hand]] = False
                self.hand = (self.hand + 1) % 4
            self.q.pop(self.hand)                          # the hand stays here, in front of the next newer one
            if self.hand == 3: self.hand = 0
        self.q.append(k)
        self.dot[k] = False
        return False
    def show(self): return ["^" * (i == self.hand) + k + "*" * self.dot[k] for i, k in enumerate(self.q)]   # ^ = the hand

rules, hits = [LRU(), LFU(), SIEVE()], [0, 0, 0]
for k in BEFORE:
    for r in rules: r.read(k)
print(f"{'ms':>5} {'read':4}  {'LRU':18}{'LFU':22}SIEVE")
print(f"{'':10}  " + "  ".join(f"  {' '.join(r.show()):<{w}}" for r, w in zip(rules, (14, 18, 0))))
for ms, k in READS:
    line = []
    for i, (r, w) in enumerate(zip(rules, (14, 18, 0))):
        hit = r.read(k)
        hits[i] += hit
        line.append(f"{'+' if hit else '-'} {' '.join(r.show()):<{w}}")
    print(f"{ms:5.1f} {k:4}  " + "  ".join(line))
print("hits        " + "".join(f"{h:<{w}}" for h, w in zip(hits, (18, 22, 0))))
assert hits == [4, 3, 4]

shelf, best, keys = {"C", "D", "A", "B"}, 0, [k for _, k in READS]     # Belady: out goes the one that's needed last
for i, k in enumerate(keys):
    if k in shelf: best += 1
    else:
        shelf.remove(max(sorted(shelf), key=lambda b: keys.index(b, i) if b in keys[i:] else 99))
        shelf.add(k)
forgetful = LFU(forgets=True)
print(f"who knows the future finds {best}, an LFU that forgets the counts of evicted keys {[forgetful.read(k) for k in BEFORE + keys][6:].count(True)}")
