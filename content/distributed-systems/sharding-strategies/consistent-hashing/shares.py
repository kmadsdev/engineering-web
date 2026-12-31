# Numbers of three graphs. python3 shares.py moved | points
# moved:  how many keys change their server from N to N + 1 servers, old rule and ring
# points: load of the fullest server for 1 to 1,000 points per server, 400 random rings each
import math
import random
import sys


def modulo_moved(n):                          # exact: all remainders that a number can have by n and by n + 1
    return sum(r % n != r % (n + 1) for r in range(n * (n + 1))) / (n * (n + 1))


def shares(servers, points, dice):            # part of the circle that belongs to each server
    marks = sorted((dice.random(), s) for s in range(servers) for _ in range(points))
    part, last = [0.0] * servers, marks[-1][0] - 1
    for place, s in marks:
        part[s] += place - last
        last = place
    return part


def moved():
    print("  N   old rule    ring: mean of 200 rings, 5 % and 95 % (160 points per server)")
    for n in (2, 4, 6, 9, 19, 49):
        assert abs(modulo_moved(n) - n / (n + 1)) < 1e-12
        dice = random.Random(n)
        got = sorted(shares(n + 1, 160, dice)[n] for _ in range(200))
        print(f"{n:3} {modulo_moved(n):9.1%} {sum(got) / 200:9.1%} {got[10]:9.1%} {got[189]:7.1%}")


def points():
    n, rings = 5, 400
    print("points  fullest server / average: mean, 5 %, 95 %    spread of a share, simulated and by formula")
    for v in (1, 3, 10, 30, 100, 160, 300, 1000):
        dice = random.Random(v)
        runs = [shares(n, v, dice) for _ in range(rings)]
        top = sorted(max(r) * n for r in runs)
        sd = math.sqrt(sum((x * n - 1) ** 2 for r in runs for x in r) / (n * rings))
        formula = math.sqrt((n - 1) / (n * v + 1))
        assert abs(sd / formula - 1) < 0.08
        print(f"{v:6} {sum(top) / rings:9.2f} {top[20]:6.2f} {top[379]:6.2f} {sd:26.1%} {formula:8.1%}")
    print(f"one point each, by hand: 1 + 1/2 + 1/3 + 1/4 + 1/5 = {sum(1 / k for k in range(1, n + 1)):.2f}")


{"moved": moved, "points": points}[sys.argv[1] if len(sys.argv) > 1 else "points"]()
