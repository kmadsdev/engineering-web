"""A set of many different NaN, in each Python that's installed. Run: python3 nan.py (about 6 seconds)"""
import shutil
import subprocess
import sys

ONE = """
import sys
from time import perf_counter
row = []
for n in (2500, 5000, 10000):
    values = [float("nan") for _ in range(n)]
    best = 1e9
    for _ in range(3):
        start = perf_counter()
        many = set(values)
        best = min(best, (perf_counter() - start) * 1000)
    assert len(many) == n
    row.append(best)
print("Python %d.%-4d" % sys.version_info[:2] + "".join("%12.2f" % ms for ms in row)
      + ("%14.1f" % (row[-1] * 1e6 / (n * (n - 1) / 2)) if sys.version_info < (3, 10) else "%14s" % "-"))
"""
print("ms to build" + "".join(f"{n:>12,}" for n in (2500, 5000, 10000)) + "   ns per pair")
seen = set()
for name in ("/usr/bin/python3", "python3", "python3.15"):
    if shutil.which(name):
        version = subprocess.run([name, "-V"], capture_output=True, text=True, check=True).stdout
        if version not in seen:
            seen.add(version)
            sys.stdout.flush()
            subprocess.run([name, "-c", ONE], check=True, timeout=50)
