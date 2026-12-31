# Measures 1 to 400 threads with tasks of 5 ms computing and 45 ms waiting. Run: python3 rate.py   (starts Rate.java, 14 s)
import jrun

rows = {}
for line in jrun.run(["Rate.java"]).stdout.splitlines():
    kind, *numbers = line.split()
    if kind == "machine":
        cores = int(numbers[0])
        continue
    n, rate, took, slept = int(numbers[0]), *map(float, numbers[1:])
    if (kind, n) not in rows or rate > rows[kind, n][0]:       # two rounds, the faster one counts
        rows[kind, n] = rate, took, slept
print(f"this computer has {cores} cores, 8 fast and 2 slow ones" if cores == 10 else f"this computer has {cores} cores")
print("\ncontrol runs         threads   tasks/s   one task takes")
for kind, n in ("compute", 1), ("compute", 8), ("compute", 20), ("compute", 100), ("wait", 8), ("wait", 400):
    print(f"only {'computing' if kind == 'compute' else 'waiting  '}       {n:7}   {rows[kind, n][0]:7.0f}   {rows[kind, n][1]:9.1f} ms")
wall = max(rows["compute", n][0] for n in (8, 20, 100))
one = rows["mixed", 1][1]
print(f"\n5 ms + 45 ms         threads   tasks/s   one task takes   of it computing or in line   waiting")
for n in 1, 8, 20, 40, 80, 100, 200, 400:
    rate, took, slept = rows["mixed", n]
    print(f"                     {n:7}   {rate:7.0f}   {took:9.1f} ms   {took - slept:19.1f} ms   {slept:11.1f} ms")
print(f"\none task alone: {one:.1f} ms. The most that only computing reaches: {wall:.0f}/s")
single = rows["compute", 1][0]
print(f"in cores as fast as one fast core alone: {wall:.0f} / {single:.0f} = {wall / single:.1f}")
print(f"threads that this needs: {wall:.0f}/s x {one / 1000:.4f} s = {wall * one / 1000:.0f}")
print(f"with 80 threads it does {rows['mixed', 80][0] / wall:.0%} of that. 400 threads / {rows['mixed', 400][0]:.0f}/s = {400 / rows['mixed', 400][0]:.2f} s per task")
