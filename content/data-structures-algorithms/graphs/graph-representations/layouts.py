"""Compiles layouts.c and prints what it measures. Run: python3 layouts.py N M     (vertices, edges; two graphs on the page)"""
import os, subprocess, sys, tempfile
if len(sys.argv) != 3 or not all(a.isdecimal() and 1000 <= int(a) <= 64_000_000 for a in sys.argv[1:]):
    sys.exit(__doc__)
n, m = map(int, sys.argv[1:])
here = os.path.dirname(os.path.abspath(__file__))
name = ["bit matrix", "edge list", "linked lists", "array per vertex", "strip with room", "strip (CSR)"]
runs = 2
with tempfile.TemporaryDirectory() as folder:
    exe = os.path.join(folder, "layouts")
    subprocess.run(["xcrun", "--sdk", "macosx", "cc", "-O2", "-o", exe, os.path.join(here, "layouts.c")], check=True)
    table = {}
    for _ in range(runs):
        out = subprocess.run([exe, str(n), str(m)], check=True, capture_output=True, text=True).stdout
        for line in out.splitlines():
            k, *values = line.split()
            table.setdefault(int(k), []).append([float(v) for v in values])
print(f"{n:,} vertices, {m:,} edges, best of {runs} runs with {3 if m > 1_000_000 else 20} rounds each")
print(f"{'layout':<17}{'bytes':>7}{'build':>8}{'all edges':>11}{'one row':>12}{'has edge':>12}{'add edge':>10}")
print(f"{'':<17}{'/edge':>7}{'ns/edge':>8}{'ns/edge':>11}{'ns':>12}{'ns':>12}{'ns':>10}")
parts, back = ([min(column) for column in zip(*table.pop(k))] for k in (6, 7))
for k, rows in table.items():
    b = [min(column) for column in zip(*rows)]
    build = "-" if k == 1 else f"{b[1]:.1f}"
    print(f"{name[k]:<17}{b[0]:>7.1f}{build:>8}{b[2]:>11.2f}{b[3]:>12,.0f}{b[4]:>12,.0f}{b[5]:>10,.0f}")
print(f"add edge to the strip: {parts[0]:,.0f} ns for moving targets, {parts[1]:,.0f} ns for raising offsets")
best = {k: [min(column) for column in zip(*rows)] for k, rows in table.items()}
linked, tight = best[2], best[5]
print(f"linked lists against the strip: one row {linked[3] / tight[3]:.1f} times as long, all edges {linked[2] / tight[2]:.0f} times")
print(f"building the strip anew takes {tight[1] * m / 1e6:.3g} ms, as long as {tight[1] * m / tight[5]:.0f} inserts into it")
print(f"who points to v? the strip {back[0]:,.0f} ns, its reverse {back[1]:,.0f} ns, {float(f'{back[0] / back[1]:.2g}'):,.0f} times as quick, built in {back[2] / 1e6:.3g} ms")
