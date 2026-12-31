# Why does `text += part` get slower in a long text? Run: python3 growth.py   (starts growth.c too)
import os, shutil, subprocess, sys, tempfile, time

PART = "x" * 65

def grow(start, blocks=4, appends=200_000):
    """Appends to a text that is already `start` letters long. Time per append, and how often it moved."""
    text, moved, times = "a" * start, 0, []
    for _ in range(blocks):
        t = time.perf_counter()
        for _ in range(appends):
            text += PART
        times.append((time.perf_counter() - t) * 1e9 / appends)
    where = id(text)
    for _ in range(20_000):                       # counted apart from the timing
        text += PART
        moved += id(text) != where
        where = id(text)
    return times, moved

print("Python %s, ns per append, in blocks of 13 MB" % sys.version.split()[0])
for start in (0, 104_000_000):
    runs = [grow(start) for _ in range(3)]
    best = [min(r[0][i] for r in runs) for i in range(4)]
    print("start at %3d MB  " % (start // 10**6) + "".join("%8.0f" % t for t in best) + "   new address %d times in the last 20,000" % runs[0][1])

cc = (["xcrun", "--sdk", "macosx"] if shutil.which("xcrun") else []) + ["cc"]
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "growth")
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "growth.c")
    subprocess.run(cc + ["-O2", "-o", program, source], check=True)
    print("\nC, realloc: microseconds per growth, up to growth number ...")
    runs = [subprocess.run([program], capture_output=True, text=True, check=True).stdout.splitlines() for _ in range(3)]
print(runs[0][0])
for same in zip(*(r[1:] for r in runs)):          # the smallest of three runs for each time
    times = [min(float(line[26 + 8 * i:34 + 8 * i]) for line in same) for i in range(4)]
    print(same[0][:26] + "".join("%8.1f" % t for t in times) + same[0][58:])
    if same[0].startswith("2 MB, 16 KB"):
        last = times[3]
print("800 growths x %.0f us / 200,000 appends = %.0f ns per append" % (last, last * 1000 * 800 / 200_000))
