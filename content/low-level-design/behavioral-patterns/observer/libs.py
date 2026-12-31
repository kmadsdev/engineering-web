# The rules of real libraries, found by trying all 55 pairs. Needs Node and Java.
# Run: python3 libs.py    or one part: python3 libs.py added     python3 libs.py same     python3 libs.py warn     python3 libs.py weak
import os, shutil, subprocess, sys
from rules import judge
HERE = os.path.dirname(os.path.abspath(__file__))

def start(*command):
    if not shutil.which(command[0]):
        sys.exit(f"{command[0]} isn't installed here")
    return subprocess.run(command, cwd=HERE, capture_output=True, text=True, timeout=60, check=True).stdout

what = " ".join(sys.argv[1:])
if what in ("warn", "same"):
    print(start("node", "libs.js", what), end="")          # libs.js
elif what == "weak":
    print(start("java", "Weak.java"), end="")               # Weak.java
elif what == "added":
    for line in start("node", "libs.js", "added").splitlines():
        name, who, called = line.split()
        print(f"{name:13} the {'first' if who == '0' else 'last'} of three adds a new one: {'heard in the same round' if '3' in called else 'not heard in this round'}")
elif what == "":
    runs = {}
    for line in (start("node", "libs.js", "pairs") + start("java", "Libs.java")).splitlines():   # Libs.java
        name, n, i, j, called, end = line.split()
        n, i, j, called = int(n), int(i), int(j), [int(k) for k in called.split(",")]
        runs.setdefault(name, []).append((n, i, j, end, judge(called, n, i, j, None)))
    print(f"{'pairs, of 55':22}{'throws':>8}{'skipped in silence':>20}{'called after leaving':>22}{'right':>7}")
    for name, rows in runs.items():
        assert len(rows) == 55
        throws = [r for r in rows if r[3] == "throws"]
        quiet = [r for r in rows if r[3] == "returns"]
        skipped, late = [r for r in quiet if r[4][0]], [r for r in quiet if r[4][2]]
        print(f"{name:22}{len(throws):8}{len(skipped):20}{len(late):22}{len(quiet) - len(skipped) - len(late):7}")
        if name == "ArrayList":
            silent, everybody = skipped, sum(not r[4][0] for r in throws)
    assert all(i == n - 2 for n, i, *_ in silent)
    print(f"ArrayList skips in silence exactly when the last but one is being called: {sorted({(n, i + 1) for n, i, *_ in silent})}")
    print(f"ArrayList throws although everybody was called: {everybody} times")
else:
    sys.exit("Run: python3 libs.py    or: python3 libs.py added    python3 libs.py same    python3 libs.py warn    python3 libs.py weak")
