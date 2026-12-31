# Compiles speed.c, runs it, and times the same strip in Python. python3 speed.py, or python3 speed.py steps
import functools, os, platform, shutil, subprocess, sys, tempfile, time
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "build"))
from step3 import strip
from step4 import fill
COINS = (1, 4, 6)

def noted(amount, notebook):
    if amount in notebook:
        return notebook[amount]
    best = 0 if amount == 0 else float("inf")
    for last in COINS:
        if last <= amount:
            best = min(best, noted(amount - last, notebook) + 1)
    notebook[amount] = best
    return best

def cached(amount):
    @functools.lru_cache(maxsize=None)
    def ask(a):
        best = 0 if a == 0 else float("inf")
        for last in COINS:
            if last <= a:
                best = min(best, ask(a - last) + 1)
        return best
    return ask(amount)

def steps():                                # when is each place of the strip finished?
    def back(last, amount):
        while amount:
            amount -= last[amount]
    _, last = fill(8, COINS)
    jobs = [lambda a=a: fill(a, COINS) for a in range(9)] + [lambda: back(last, 8)]
    best = [1e9] * len(jobs)
    for _ in range(300):
        for i, job in enumerate(jobs):
            t = time.perf_counter()
            for _ in range(100):
                job()
            best[i] = min(best[i], (time.perf_counter() - t) / 100)
    for a in range(9):
        print(f"place {a} is filled after {best[a] * 1e6:.2f} us")
    print(f"the way back from 8 takes {best[9] * 1e6:.2f} us")

if sys.argv[1:] == ["steps"]:
    steps()
    sys.exit()
if sys.argv[1:]:
    sys.exit("python3 speed.py, or python3 speed.py steps")
with tempfile.TemporaryDirectory() as d:
    cc = ["xcrun", "--sdk", "macosx", "cc"] if shutil.which("xcrun") else ["cc"]
    subprocess.run([*cc, "-O3", "-o", d + "/speed", here + "/speed.c"], check=True)
    print(subprocess.run([d + "/speed"], check=True, capture_output=True, text=True).stdout, end="")
A = 300
jobs = [("strip", lambda: strip(A)[A]), ("notebook, a dict", lambda: noted(A, {})), ("notebook, lru_cache", lambda: cached(A))]
best = [1e9] * 3
for _ in range(1500):
    for i, (_, job) in enumerate(jobs):
        t = time.perf_counter()
        answer = job()
        best[i] = min(best[i], time.perf_counter() - t)
        assert answer == 50
print(f"Python {platform.python_version()}, amount {A}")
for (name, _), t in zip(jobs, best):
    print(f"coins in Python: {name:20} {t / A * 1e9:8.0f} ns per cell")
