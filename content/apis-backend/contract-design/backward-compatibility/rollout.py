# A new status goes live on 6 servers, one a minute, and is taken back. Run: python3 rollout.py wrong | right | row
import random, sys
PER_MINUTE = 2_000_000 / 86_400 * 60 * 0.01      # 1 % of 23 orders/s are paid in part: 13.9 a minute
SERVERS, BACK_AT, END = 6, 10, 12                # minutes: rollback at 10, look at the result at 12

def base(status): return "wait" if status == "open" else "SHIP"                  # the release of last year
def reads(status): return {"open": "wait", "partially_paid": "wait", "paid": "SHIP"}.get(status, "ask")          # knows the value, never writes it
def writes(status): return reads(status)                                         # knows it and writes it
RELEASE = {"base": (base, "open"), "reads": (reads, "open"), "writes": (writes, "partially_paid")}   # rule, what half a payment is stored as

def simulate(old, new, rng):
    fleet = lambda minute: [new if minute >= k + 1 and minute < BACK_AT else old for k in range(SERVERS)]
    waiting, shipped = [], [0, 0]                # parcels sent without the money: during the rollout, after the rollback
    minute, stored = 0.0, 0
    while minute < END:
        minute += rng.expovariate(PER_MINUTE)
        status = RELEASE[rng.choice(fleet(minute))][1]
        stored += status == "partially_paid"
        look = minute + 10 / 60                  # another server looks at the order 10 s later
        if RELEASE[rng.choice(fleet(look))][0](status) == "SHIP": shipped[look >= BACK_AT] += 1
        elif status != "open" and minute < BACK_AT: waiting.append(status)
    for status in waiting:                       # after the rollback every waiting order is looked at again
        if RELEASE[old][0](status) == "SHIP": shipped[1] += 1
    return stored, shipped

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "row":
        for status in ("open", "paid", "partially_paid", "refunded"):
            print(f"{status:15}" + "   ".join(f"{name}: {rule(status)}" for name, (rule, _) in RELEASE.items()))
        sys.exit()
    steps = {"wrong": [("base", "writes")], "right": [("base", "reads"), ("reads", "writes")]}[mode]
    for old, new in steps:
        runs = [simulate(old, new, random.Random(seed)) for seed in range(300)]
        mean = lambda f: sum(map(f, runs)) / len(runs)
        print(f"{old} -> {new}, back to {old} after {BACK_AT} minutes (mean of 300 runs)")
        print(f"  orders stored as partially_paid     {mean(lambda r: r[0]):6.1f}")
        print(f"  shipped unpaid during the rollout   {mean(lambda r: r[1][0]):6.1f}")
        print(f"  shipped unpaid after the rollback   {mean(lambda r: r[1][1]):6.1f}")
    if mode == "wrong":                          # the same by hand: k of 6 servers write, 6 - k read
        during = PER_MINUTE * sum(k * (6 - k) for k in range(7)) / 36
        stored = PER_MINUTE * (sum(range(1, 6)) / 6 + BACK_AT - 6)
        print(f"by hand: {stored:.1f} stored, {during:.1f} during, {stored - during:.1f} after")
        assert abs(mean(lambda r: r[1][0]) - during) < 1 and abs(mean(lambda r: r[0]) - stored) < 2
    else: assert sum(map(lambda r: sum(r[1]), runs)) == 0
