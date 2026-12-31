# Growth rules of seven libraries. python3 growth.py: what each rule costs. count: against the real libraries on
# this computer. factors: copies and unused places for any factor. table: copies per element for four rules.
import math, os, re, shutil, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))
SIZES = [int(x) for x in open(os.path.join(here, "go-size-classes.txt")).read().split()]

def go_round(size):                       # Go rounds up to a size class, above 32 KiB to whole pages of 8 KiB
    return next(s for s in SIZES if s >= size) if size <= 32768 - 8 else -(-size // 8192) * 8192

def go(c):
    new = 1 if c == 0 else 2 * c if c < 256 else c + (c + 3 * 256) // 4
    return go_round(new * 8) // 8

RULES = {                                 # new capacity for one more element, when all c places are taken
    "C++, libstdc++ and libc++": lambda c: max(1, 2 * c),
    "Rust Vec":                  lambda c: max(4, 2 * c),
    "Go slice":                  go,
    "C++, Microsoft":            lambda c: max(c + 1, c + c // 2),
    "Java ArrayList":            lambda c: 10 if c == 0 else c + (c >> 1),
    "JavaScript, V8":            lambda c: (c + 1) + ((c + 1) >> 1) + 16,
    "CPython list":              lambda c: (c + 1 + ((c + 1) >> 3) + 6) & ~3,
}

def grow(rule, n):
    caps, copied = [], 0
    while not caps or caps[-1] < n:
        old = caps[-1] if caps else 0
        copied += old
        caps.append(rule(old))
    return caps, copied

def costs():
    print(f"{'':27}{'17 elements':>22}{'copied':>8} |{'1,000,000: blocks':>19}{'copied each':>13}{'unused':>8}")
    for name, rule in RULES.items():
        caps, copied = grow(rule, 17)
        big, moved = grow(rule, 10**6)
        print(f"{name:27}{' '.join(map(str, caps)):>22}{copied:>8} |{len(big):>19}{moved / 1e6:>13.2f}{1 - 1e6 / big[-1]:>8.0%}")

def count():
    def run(*command):
        return subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, timeout=100, cwd=here).stdout
    found = {}
    items, caps = [], []
    for i in range(10**6):
        items.append(i)
        places = (sys.getsizeof(items) - sys.getsizeof([])) // 8
        if not caps or caps[-1] != places:
            caps.append(places)
    found["CPython list"] = (f"Python {sys.version.split()[0]}", 10**6, caps)
    java = next((j for j in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")) if j and os.path.exists(j)), None)
    if java:
        out = run(java, "--add-opens", "java.base/java.util=ALL-UNNAMED", "Capacities.java")
        found["Java ArrayList"] = ("Java 26", 10**6, [int(x) for x in out.split()])
    if shutil.which("c++"):
        found["C++, libstdc++ and libc++"] = ("libc++ of clang 21", 10**6, [int(x) for x in run(sys.executable, "native.py", "caps").split()])
    node = shutil.which("node") or shutil.which("/opt/homebrew/bin/node")
    if node:
        out = run(node, "--allow-natives-syntax", "-e", "const a = []; for (let i = 0; i < 200; i++) { a.push(i); %DebugPrint(a) }")
        caps = [int(x) for x in re.findall(r"elements: 0x\w+ <FixedArray\[(\d+)\]> \[", out)]
        found["JavaScript, V8"] = ("Node 26", 200, sorted(set(caps)))
    for name, (version, n, caps) in found.items():
        assert caps == grow(RULES[name], n)[0], (name, caps[:9])
        print(f"{name:27}{version:20}{n:>9,} appends: all {len(caps):>2} capacities as the rule says, {' '.join(map(str, caps[:7]))} ...")

def factors():
    print("factor | copies per element: worst, average | unused: worst, average | old blocks big enough at")
    for f in (1.125, 1.25, 1.5, 1.6, 1.7, 2.0):
        fit = next((k for k in range(2, 400) if sum(f**i for i in range(k - 1)) >= f**k), None)   # the last block is still in use
        ln = math.log(f)
        print(f"{f:<7}|{f / (f - 1):25.2f}{1 / ln:9.2f} |{1 - 1 / f:14.0%}{1 - (1 - 1 / f) / ln:9.0%} | {'never' if fit is None else f'growth {fit}'}")

STEPS = {"one more": lambda c: c + 1, "ten more": lambda c: c + 10, "times 1.5": lambda c: max(c + 1, c + c // 2), "times 2": lambda c: max(1, 2 * c)}

def table():
    print(f"{'elements':>9}" + "".join(f"{name:>14}" for name in STEPS) + "   (copies per element)")
    for n in (8, 17, 100, 1000, 10000):
        print(f"{n:>9,}" + "".join(f"{grow(rule, n)[1] / n:>14,.2f}" for rule in STEPS.values()))
    assert grow(STEPS["times 2"], 8)[1] == 1 + 2 + 4 and grow(STEPS["one more"], 17)[1] == 136

if __name__ == "__main__":
    ways = {"": costs, "count": count, "factors": factors, "table": table}
    what = sys.argv[1] if len(sys.argv) > 1 else ""
    if what not in ways or len(sys.argv) > 2:
        sys.exit("usage: python3 growth.py [count | factors | table]")
    ways[what]()
