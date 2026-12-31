# overlap.py: S1 is cut off right after a renewal. How often do two hold the lease at once?
# An answer that gets lost is sent again after 200 ms, then 400, 800 and so on.
# S1 waits 1 s for an answer. After that this renewal counts as failed, and nothing overlaps.
import random


def way_back(p, rng):
    ms, pause = 0.3, 200
    while rng.random() < p:
        ms, pause = ms + pause, pause * 2
    return ms


def formula(p, margin):                           # k losses in a row delay it by 200 x (2^k - 1) ms
    return sum(p ** k * (1 - p) for k in range(1, 9) if margin < 0.3 + 200 * (2 ** k - 1) <= 1000)


RULES = [("from the answer", 0, True), ("from the answer, 0.5 s margin", 500, True),
         ("from the question, 4 ms margin", 4, False)]
if __name__ == "__main__":
    rng, N = random.Random(39), 1_000_000
    print("lost   rule                             two holders for over 10 ms   formula       longest")
    for p in (0.01, 0.1, 0.3):
        backs = [way_back(p, rng) for _ in range(N)]
        for name, margin, from_answer in RULES:
            # perfect clocks: the giver ends 10 s after the question came, S1 10 s after its start
            both = [(b if from_answer else -0.3) - margin for b in backs if b <= 1000]
            share = sum(x > 10 for x in both) / N
            exact = formula(p, margin) if from_answer else 0
            assert abs(share - exact) <= 4 * (exact / N) ** 0.5 + 3e-6
            print(f"{p:4.0%}   {name:<31} {share:20.4%} {exact:16.4%} {max(0, max(both)) / 1000:10.1f} s")
