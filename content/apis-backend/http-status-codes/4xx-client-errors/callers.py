# The same sum of 4xx, from one caller or from thousands. Simulated, every rate is set. Run: python3 callers.py [big]
import random, sys
from collections import Counter

CALLERS, BASE, EXTRA = 12_000, 2_400, 3_600                 # integrations, usual 4xx a minute (1 % of 240,000 requests), new ones
MIX = {401: 0.10, 403: 0.04, 404: 0.50, 409: 0.06, 422: 0.20, 429: 0.10}      # the usual 4xx by code
WEIGHT = [1 / rank for rank in range(1, CALLERS + 1)]       # the caller of rank 10 sends a tenth of the largest one's traffic
ONE = 4_000                                                 # rank of the integration that breaks

def window(kind, minutes=10, seed=28):                      # all 4xx of ten minutes as a count per (caller, code)
    rnd = random.Random(seed); n = BASE * minutes
    seen = Counter(zip(rnd.choices(range(1, CALLERS + 1), WEIGHT, k=n), rnd.choices(list(MIX), list(MIX.values()), k=n)))
    if kind == "one broken integration": seen[ONE, 401] += EXTRA * minutes
    if kind == "your release, all callers": seen.update((c, 422) for c in rnd.choices(range(1, CALLERS + 1), WEIGHT, k=EXTRA * minutes))
    if kind == "your release, one big caller": seen[1, 422] += EXTRA * minutes
    if kind == "rights check lost": seen = Counter({k: v for k, v in seen.items() if k[1] != 403})
    return seen

def by_caller(seen, code=None):
    total = Counter()
    for (caller, c), n in seen.items():
        if code in (None, c): total[caller] += n
    return total

def minutes(kind, seed=5):                                  # 4xx in each of 60 minutes, the change comes at minute 30
    rnd = random.Random(seed); lost = MIX[403] * BASE
    after = {"rights check lost": -lost, "usual": 0}.get(kind, EXTRA)
    return [round(rnd.gauss(m, m ** 0.5)) for m in [BASE] * 30 + [BASE + after] * 30]

KINDS = ["usual", "one broken integration", "your release, all callers", "rights check lost"]
if __name__ == "__main__":
    if sys.argv[1:] == ["big"]: KINDS = ["your release, one big caller"]
    print(f"{'':30}{'4xx/min':>8}{'code that moved':>17}{'its callers':>13}{'largest of them':>17}")
    for kind in KINDS:
        seen = window(kind); code = {"one broken integration": 401, "rights check lost": 403}.get(kind, 422)
        who = by_caller(seen, code); n = sum(who.values()); usual = sum(by_caller(window("usual"), code).values())
        print(f"{kind:30}{sum(seen.values()) / 10:>8,.0f}{f'{code}: {usual // 10} to {n // 10}' if kind != 'usual' else '-':>17}"
              f"{len(who):>13,}{max(who.values()) / n if n else 0:>17.1%}")
    share = WEIGHT[0] / sum(WEIGHT)                         # by hand: 1 / (1 + 1/2 + ... + 1/12,000)
    print(f"by hand, share of the largest caller: 1 / {sum(WEIGHT):.2f} = {share:.1%}")
    if len(KINDS) > 1: assert abs(max(by_caller(window(KINDS[2]), 422).values()) / sum(by_caller(window(KINDS[2]), 422).values()) - share) < 0.01
