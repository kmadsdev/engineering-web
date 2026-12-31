# The half-broken switch of 2020 with the toy Raft of build/: three servers, the link leader - S3 is dead.
# How long does plain Raft need until a leader stays? 100 random runs. Run: python3 switch.py (about 15 s)
import os
import sys
from statistics import median
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
import step3
import answer3

def run(kind, seed, write_every=50):
    leaders = []

    class Counted(kind):
        def lead(self):
            leaders.append((self.net.now, self.name))
            super().lead()

    net, servers = step3.cluster(3, seed=seed, quiet=True, kind=Counted)
    net.cut("S1", "S3")

    def write():
        for s in servers:
            if s.role == "leader":
                s.propose("ana -1")
                break
        net.at(write_every, write)

    net.at(1, write)
    net.run(5000)
    return leaders

def example(kind):                                    # Howard and Abraham: S4 reaches only S2, S5 only S3
    wins = []

    class Counted(kind):
        def lead(self):
            wins.append(self.net.now)
            super().lead()

    net, servers = step3.cluster(5, quiet=True, kind=Counted)
    net.cut("S4", "S1", "S3", "S5")
    net.cut("S5", "S1", "S2", "S4")
    net.run(360_000)
    return len(wins), wins[-1] / 1000 if wins else 0

for name, kind in (("plain Raft", step3.Server), ("PreVote", answer3.Server)):
    runs = [run(kind, seed) for seed in range(100)]
    last = [r[-1] if r else (0, "S1") for r in runs]
    print(f"{name:10}  elections won: median {median(len(r) for r in runs):.0f}, at most {max(len(r) for r in runs)}. "
          f"Calm after {median(t for t, _ in last):.0f} ms at the median, {max(t for t, _ in last):.0f} ms at most. "
          f"S2 leads in the end: {sum(n == 'S2' for _, n in last)} of 100")
print("five servers, S4 reaches only S2, S5 only S3, six minutes:")
for name, kind in (("plain Raft", step3.Server), ("PreVote", answer3.Server)):
    print("%-10s  %d elections won, the last one after %.0f s" % (name, *example(kind)))
