"""Praça from users to dollars, and how wrong it can be.
Run: python3 estimate.py bill|day|steps|inputs|machines|doubt      (standard library only, 8 seconds)"""
import math, random, sys
USERS, OPENS, CPU_MS, KB_OUT, PEAK = 50e6, 10, 5, 40, 17000 / (50e6 * 10 / 86400)      # the peak factor is 2.94
POSTS, KB_IN, INDEX, COPIES, FILL = 10e6, 2, 1.4, 3, 0.7
HOURS, ZONES, TARGET = 730, 3, 0.60                      # a month, zones, busy share after losing a zone
RANGE = dict(users=1.2, opens=2, peak=1.5, cpu=2, kb=2, kb_in=2)     # 90 % within this factor
MIDDLE = dict(users=USERS, opens=OPENS, peak=PEAK, cpu=CPU_MS, kb=KB_OUT, kb_in=KB_IN)
SHARE = [2.4, 1.4, .8, .5, .4, .6, 1.4, 2.8, 3.6, 3.4, 3.2, 3.4, 4.4, 4.2, 3.4, 3.4, 3.8, 4.8, 6.6, 9.4, 12.24, 11.6, 7.8, 4.46]
Z = 1.645                                                # 90 % of a bell curve lie within 1.645 standard deviations

def transfer(gb):                                        # dollars for one month to the internet
    cost, low = 0, 0
    for top, price in ((10240, .09), (51200, .085), (153600, .07), (float("inf"), .05)):
        cost += max(0, min(gb, top) - low) * price; low = top
    return cost

def bill(users=USERS, opens=OPENS, peak=PEAK, cpu=CPU_MS, kb=KB_OUT, kb_in=KB_IN):
    avg = users * opens / 86400
    busy = avg * peak * cpu / 1000                       # vCPUs busy at the peak
    vms = ZONES * math.ceil(busy / TARGET / (ZONES - 1) / 4 - 1e-9)
    out_gb = avg * kb * 3600 * HOURS / 1e6
    disk_gb = POSTS * kb_in * 365 / 1e6 * INDEX * COPIES / FILL
    parts = vms * .192 * HOURS, disk_gb * .08, transfer(out_gb)
    return avg, busy, vms, avg * peak * kb * 8 / 1e6, out_gb, disk_gb, parts

def total(**change): return sum(bill(**change)[6])
def factor(names): return math.exp(math.sqrt(sum(math.log(RANGE[n]) ** 2 for n in names)))
def rates(): return [s / 100 * USERS * OPENS / 3600 for s in SHARE]
def quantile(v, q): return v[int(q * len(v))]
def normal(x): return (1 + math.erf(x / math.sqrt(2))) / 2
def worlds(n=200_000):                                   # n possible worlds, every input drawn from its range
    rng = random.Random(7)
    for _ in range(n):
        yield {k: m * math.exp(rng.gauss(0, math.log(RANGE[k]) / Z)) for k, m in MIDDLE.items()}

IDEAL = bill()[1] / TARGET * 3 / 2 / 4                   # 53.1 machines before rounding up
SIGMA = math.log(factor(["users", "opens", "peak", "cpu"])) / Z
STEPS = [("50 M users a day", ["users"], USERS), ("x 10 opens each", ["users", "opens"], USERS * OPENS),
         ("/ 86,400 seconds", ["users", "opens"], USERS * OPENS / 86400),
         ("x 2.94 at the peak", ["users", "opens", "peak"], 17000), ("x 5 ms of CPU", ["users", "opens", "peak", "cpu"], 85),
         ("machines", ["users", "opens", "peak", "cpu"], IDEAL)]

assert round(transfer(900_000)) == 48891 and round(total()) == 45381 and bill()[2] == 54
assert abs(sum(SHARE) - 100) < 1e-9 and round(max(rates())) == 17000

def show(what):
    if what == "bill":
        avg, busy, vms, gbit, out_gb, disk_gb, parts = bill()
        print(f"{avg:,.0f}/s on average, {avg*PEAK:,.0f}/s at the peak, {busy:.0f} busy vCPUs, {vms} machines")
        print(f"{gbit:.2f} Gbit/s, {out_gb/1000:,.0f} TB out a month, {disk_gb/1000:.1f} TB of disk after a year")
        print("compute %.0f + disks %.0f + transfer %.0f" % parts, "= %.0f dollars a month" % sum(parts))
    if what == "day":
        r = rates(); few = 8 * 4 / .005                  # 8 machines, every vCPU busy all the time
        print("opens/s by hour:", " ".join(f"{x:.0f}" for x in r))
        over = [x - few for x in r if x > few]
        print(f"8 machines end at {few:,.0f}/s: too few for {len(over)} hours, {sum(over)*3600/1e6:.0f} M of 500 M opens = {sum(over)*3600/5e8:.0%}")
        print(f"planned with the average and all spare: {3*math.ceil(USERS*OPENS/86400*.005/.6/2/4)} machines, at the peak {85/(3*math.ceil(USERS*OPENS/86400*.005/.6/2/4)*4):.0%} busy")
    if what == "steps":
        for name, used, mid in STEPS:
            f = factor(used)
            print(f"{name:20} {mid/f:>14,.0f} {mid:>14,.0f} {mid*f:>14,.0f}   within a factor of {f:.2f}")
        print(f"all four wrong in the same direction: {math.prod(RANGE[n] for n in ('users','opens','peak','cpu')):.1f}")
    if what == "inputs":
        rows = [(k, total(**{k: MIDDLE[k] / f}), total(**{k: MIDDLE[k] * f})) for k, f in RANGE.items()]
        for k, low, high in sorted(rows, key=lambda r: r[1] - r[2]):
            print(f"{k:6} x or / {RANGE[k]:<4} {low:>8,.0f} {high:>8,.0f}   moves the bill by {high-low:>7,.0f}")
        gz = transfer(bill()[4] * .35)
        print(f"answer packed to 35 %: transfer {gz:,.0f} instead of {bill()[6][2]:,.0f}, bill {total()-bill()[6][2]+gz:,.0f}")
        v = sorted(total(**w) for w in worlds())
        print(f"all at once: 90 % between {quantile(v,.05):,.0f} and {quantile(v,.95):,.0f}, middle {quantile(v,.5):,.0f}, mean {sum(v)/len(v):,.0f}")
    if what == "machines":
        v = sorted(bill(**w)[2] for w in worlds()); n = len(v)
        print(f"drawn:   90 % between {quantile(v,.05)} and {quantile(v,.95)}, median {quantile(v,.5)}, mean {sum(v)/n:.1f}")
        print(f"formula: 90 % between {IDEAL*math.exp(-Z*SIGMA):.1f} and {IDEAL*math.exp(Z*SIGMA):.1f}, median {IDEAL:.1f}, mean {IDEAL*math.exp(SIGMA**2/2):.1f} (not rounded up)")
        for m in (54, 90, 123, 156):
            print(f"{m:4} machines are enough in {sum(x <= m for x in v)/n:.0%} of the worlds, formula {normal(math.log(m/IDEAL)/SIGMA):.0%}")
        print(f"54 machines, all zones up, every vCPU busy: {normal(math.log(216/85)/SIGMA):.0%}, one zone gone: {normal(math.log(144/85)/SIGMA):.0%}")
    if what == "doubt":
        rng, n, sd = random.Random(7), 400_000, 1 / Z    # four inputs, 90 % of each within a factor of 2, counted in doublings
        for name, draw in (("independent", lambda: sum(rng.gauss(0, sd) for _ in range(4))), ("all off together", lambda: 4 * rng.gauss(0, sd))):
            v = [draw() for _ in range(n)]
            off = sorted(abs(x) for x in v)
            print(f"{name:17} 90 % within a factor of {2**quantile(off,.9):5.2f}, mean / median {sum(2**x for x in v)/n:.2f}")
        z = min((abs(2 * normal(i / 1000) - 1 - .41), i / 1000) for i in range(2000))[1]
        print(f"a 90 % range that catches 41 % of the truths is {Z/z:.1f} times too narrow: a factor of 2 should have been {2**(Z/z):.1f}")

if __name__ == "__main__":
    for what in sys.argv[1:] or ["bill", "day", "steps", "inputs", "machines", "doubt"]:
        show(what)
