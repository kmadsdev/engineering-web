# Which servers can be right at the same time? Interval intersection as in RFC 5905, section 11.2.1, simplified.
# Run: python3 sources.py     (offsets and root distances in ms, chosen for the page)
USNO_JUMP = -378_691_200_000.0                       # 4,383 days back, as on November 19, 2012

def select(src):
    n = len(src)
    edges = sorted([(o - d, 0, 1) for _, o, d in src] + [(o + d, 1, -1) for _, o, d in src])
    depth = best = 0; low = high = None
    for x, _, step in edges:
        depth += step
        if step == 1 and depth > best: best, low, high = depth, x, None
        elif step == -1 and depth == best - 1 and high is None: high = x
    if 2 * best <= n: return f"{best} of {n} agree: no majority, the clock isn't touched"
    out = [name for name, o, d in src if o + d < low or o - d > high]
    return f"{best} of {n} agree on {low:.2f} to {high:.2f} ms, thrown out: {', '.join(out) or 'nobody'}"

N, E, S = ("North", 50.55, 1.80), ("East", 50.10, 2.10), ("South", 51.20, 1.60)
L1, L2 = ("Liar1", USNO_JUMP, 1.80), ("Liar2", USNO_JUMP, 1.80)
for name, src in [("1 liar alone", [L1]), ("1 good, 1 liar", [N, L1]), ("2 good, 1 liar", [N, E, L1]),
                  ("3 good, 1 liar", [N, E, S, L1]), ("2 good, 2 liars", [N, E, L1, L2]),
                  ("3 good, 2 liars", [N, E, S, L1, L2]), ("1 good, 2 liars", [N, L1, L2])]:
    print(f"{name:16s} {select(src)}")
