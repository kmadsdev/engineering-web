"""Latency of a service on one vCPU when the host takes part of it away.
Run: python3 neighbor.py        A simulation (requests at random, 5 ms of CPU on average,
the vCPU 60 % busy) next to the formula 5 / (1 - stolen - 0.6)."""
import math, random
S, LOAD, N = 5.0, 0.6, 200_000

def finish(start, work, stolen, period):
    """When is `work` ms of CPU done, if the first part of each period belongs to others?"""
    gone, own = stolen * period, (1 - stolen) * period
    k, x = divmod(start, period)
    done = k * own + max(0.0, x - gone) + work      # own CPU time since the beginning
    k, x = divmod(done, own)
    return k * period + gone + x if x > 1e-9 else k * period

def run(stolen, period=1.0, seed=11):
    rnd, t, end, times = random.Random(seed), 0.0, 0.0, []
    for _ in range(N):
        t += rnd.expovariate(LOAD / S)
        end = finish(max(t, end), rnd.expovariate(1 / S), stolen, period)
        times.append(end - t)
    times.sort()
    return sum(times) / N, times[int(0.99 * N)]

def formula(stolen):
    return S / (1 - stolen - LOAD)

def shown(stolen):
    """The guest counts only the moments in which it wanted to run: busy share x stolen."""
    return LOAD / (1 - stolen) * stolen

ROWS = [0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30, 0.35]

def main():
    print("taken   steal shown   formula ms   simulated ms   p99 ms   one piece of 40 ms in 200 ms")
    for s in ROWS:
        mean, p99 = run(s)
        lump = f"{run(s, 200.0)[0]:.1f}" if s == 0.20 else ""
        print(f"{s:>5.0%} {shown(s):>12.1%} {formula(s):>12.1f} {mean:>13.1f} {p99:>11.0f}   {lump}")
        assert abs(mean / formula(s) - 1) < 0.12
    assert abs(formula(0.20) - 25) < 1e-9           # 5 / (1 - 0.2 - 0.6)
    assert abs(shown(0.20) - 0.15) < 1e-9           # 0.6 / 0.8 x 0.2

if __name__ == "__main__":
    main()
