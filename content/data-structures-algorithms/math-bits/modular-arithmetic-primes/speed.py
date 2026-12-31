"""Measures remainders, prime tests and sieves in C. Run alone on the computer: python3 speed.py"""
import math
import subprocess
import sys
import tempfile
from pathlib import Path

here = Path(__file__).parent
with tempfile.TemporaryDirectory() as folder:
    cc = ["xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else ["cc"]
    subprocess.run([*cc, "-O2", "-o", folder + "/speed", str(here / "speed.c")], check=True)
    rows = [line.split(",") for line in subprocess.run([folder + "/speed"], check=True, capture_output=True, text=True, timeout=55).stdout.splitlines()]

def nice(ns):
    return f"{ns:.0f} ns" if ns < 1e3 else f"{ns / 1e3:.1f} us" if ns < 1e6 else f"{ns / 1e6:.1f} ms" if ns < 1e9 else f"{ns / 1e9:.2f} s"

print("one step, the next waits for it")
cycle = float(rows[0][1])                                   # an addition takes one cycle
for name, ns in (r for r in rows if r[0].startswith("x")):
    print(f"  {name:47} {float(ns):6.2f} ns  {float(ns) / cycle:4.0f} cycles")
print("proving that a number is prime    trial division   divisions   12 bases")
for name, trial, miller in (r for r in rows if r[0].startswith("prime")):
    n = int(name.split()[1])
    print(f"  {n:<20} {math.log2(n):4.0f} bits   {nice(float(trial)):>12}   {math.isqrt(n) // 2:>10,}   {nice(float(miller)):>8}")
print("counting all primes below")
expected = {100_000_000: 5_761_455, 1_000_000_000: 50_847_534}
for name, count, ms in (r for r in rows if r[0].startswith("sieve")):
    how, n = name.split()[1], int(name.split()[2])
    assert int(count) == expected[n]
    memory = f"{n / 1e6:.0f} MB" if how == "bytes" else "128 KiB at a time"
    print(f"  {n:>13,}   {how:6}  {memory:17}  {int(count):>10,} primes  {float(ms):6.0f} ms, {float(ms) * 1e6 / int(count):5.1f} ns per prime")
