# One million numbers, sorted with the rule handed over in eight ways. Run: python3 speed.py
import os, platform, random, subprocess, sys, tempfile, time
from functools import cmp_to_key
HERE = os.path.dirname(os.path.abspath(__file__))
CXX = ["xcrun", "--sdk", "macosx", "c++"] if sys.platform == "darwin" else ["c++"]
N = 1_000_000
asked = 0

def compare(a, b):
    return (a > b) - (a < b)

def key(a):
    return a

def compare_counted(a, b):
    global asked
    asked += 1
    return (a > b) - (a < b)

def main():
    global asked
    with tempfile.TemporaryDirectory() as folder:
        program = os.path.join(folder, "speed")
        subprocess.run([*CXX, "-O2", "-std=c++17", "-o", program, os.path.join(HERE, "speed.cpp")], check=True)
        out = subprocess.run([program], check=True, capture_output=True, text=True).stdout
    rows = [(name, float(ms), int(calls)) for name, ms, calls in (line.split("|") for line in out.splitlines())]
    control = [ms for name, ms, calls in rows if name == "control"]
    rows = [row for row in rows if row[0] != "control"]
    source = random.Random(53)
    start = [source.getrandbits(32) - 2**31 for _ in range(N)]
    good = sorted(start)
    ways = {"Python, cmp_to_key": dict(key=cmp_to_key(compare)), "Python, key": dict(key=key), "Python, no rule given": {}}
    best = dict.fromkeys(ways, 1e9)
    for turn in range(5):
        for name, options in ways.items():
            if turn > 1 and "cmp" in name:      # the slow one twice, the others five times
                continue
            t = time.perf_counter()
            result = sorted(start, **options)
            best[name] = min(best[name], (time.perf_counter() - t) * 1000)
            assert result == good
    sorted(start, key=cmp_to_key(compare_counted))
    calls = [asked, N, 0]                       # a key function is called once per element
    rows += [(name, best[name], count) for name, count in zip(ways, calls)]
    print(f"{'rule handed over as':34} {'time':>9} {'calls of it':>12} {'time / calls':>13}")
    for name, ms, count in rows:
        print(f"{name:34} {ms:6.0f} ms " + (f"{count:12,}" + (f" {ms * 1e6 / count:10.1f} ns" if count > N else "") if count else f"{'unknown' if 'sort' in name else 0:>12}"))
    if control:                                 # only with libc++ 21, whose mark has this name
        print(f"control: a rule of our own that carries the library's mark takes {control[0]:.0f} ms")
    print(f"(smallest of 5 rounds in C++, of 5 in Python {platform.python_version()}, of 2 for cmp_to_key)")

main()
