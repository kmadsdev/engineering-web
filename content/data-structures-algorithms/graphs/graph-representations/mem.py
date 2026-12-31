"""Bytes per edge of four Python layouts. 100,000 vertices, 1,600,000 edges. Run: python3 mem.py     or, for the three in Mem.java: python3 mem.py java"""
import gc, os, random, shutil, subprocess, sys, tracemalloc
from array import array
if sys.argv[1:] == ["java"]:
    java = next((p for p in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")) if p and os.path.exists(p)), None)
    if not java:
        sys.exit("no java found")
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Mem.java")
    sys.exit(subprocess.run([java, "-Xmx2g", "-XX:+UseSerialGC", source]).returncode)
if sys.argv[1:]:
    sys.exit(__doc__)
N, M = 100_000, 1_600_000
draw = random.Random(1)
src, dst = array("i", (draw.randrange(N) for _ in range(M))), array("i", (draw.randrange(N) for _ in range(M)))

def dicts():                                             # as NetworkX keeps it: a dict of dicts of dicts
    g = {u: {} for u in range(N)}
    for u, v in zip(src, dst): g[u][v] = {}
    return g
def sets():
    g = {u: set() for u in range(N)}
    for u, v in zip(src, dst): g[u].add(v)
    return g
def lists():
    g = [[] for _ in range(N)]
    for u, v in zip(src, dst): g[u].append(v)
    return g
def strip():
    offsets, targets = array("i", [0]) * (N + 1), array("i", [0]) * M
    for u in src: offsets[u + 1] += 1
    for u in range(N): offsets[u + 1] += offsets[u]
    free = offsets[:]
    for u, v in zip(src, dst): targets[free[u]] = v; free[u] += 1
    return offsets, targets

for name, make in (("dict of dict of dict", dicts), ("dict of sets", sets), ("list of lists", lists), ("two arrays", strip)):
    gc.collect(); tracemalloc.start()
    graph = make(); gc.collect()
    print(f"{name:<22}{tracemalloc.get_traced_memory()[0] / M:7.1f} bytes per edge")
    tracemalloc.stop(); del graph
