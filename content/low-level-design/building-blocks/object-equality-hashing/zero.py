"""Numbers that disagree about being equal, in three languages. Run: python3 zero.py
Each cell: what the languages' signs say, and how many keys a map makes of the two."""
import shutil
import subprocess
from pathlib import Path

from java import find_java

HERE = Path(__file__).resolve().parent


def ask(command):
    if not command[0] or not shutil.which(command[0]):
        return None
    out = subprocess.run(command, capture_output=True, text=True, check=True, timeout=50, cwd=HERE).stdout
    return dict(line.split("|") for line in out.splitlines())


def table(head, columns):
    print(f"{head:<20}" + "".join(f"{name:>16}" for name, _ in columns))
    rows = list(next(c for _, c in columns if c))
    for row in rows:
        print(f"{row:<20}" + "".join(f"{(c[row] if c else 'not here'):>16}" for _, c in columns))


pythons = []
for name in ("/usr/bin/python3", "python3", "python3.15"):
    if shutil.which(name):
        version = subprocess.run([name, "-c", "import sys; print('%d.%d' % sys.version_info[:2])"],
                                 capture_output=True, text=True, check=True).stdout.strip()
        if version not in [v for v, _ in pythons]:
            pythons.append((version, name))
table("Python: ==, keys", [("Python " + v, ask([name, "zero_one.py"])) for v, name in pythons])
print()
table("==, equals, keys", [("Java", ask([find_java(), "Zero.java"]))])
print()
table("===, Object.is, keys", [("JavaScript", ask(["node", "zero.js"]))])
