# Time of a call (bench.c), then of one whole put on the three stores of build/step5.py.
# .research/lab python3 bench.py
import sys, tempfile, time
from compiler import out
sys.path.insert(0, "build")
from step3 import Server
from step5 import DiskStore, HttpStore, MemoryStore
with tempfile.TemporaryDirectory() as tmp:
    out("clang", "-O2", "bench.c", "-o", tmp + "/bench")
    print(out(tmp + "/bench"), end="", flush=True)
with tempfile.TemporaryDirectory() as folder, Server(MemoryStore()) as port:
    stores, picture, times = [MemoryStore(), DiskStore(folder), HttpStore(port)], bytes(18_000), {}
    for turn in range(1500):
        for store in stores:
            start = time.perf_counter_ns(); store.put("avatar/42", picture)
            times.setdefault(type(store).__name__, []).append(time.perf_counter_ns() - start)
    for name, t in times.items():
        t.sort(); print(f"put, {name:12}{t[len(t) // 2] / 1000:7.1f} us in the middle, {t[len(t) * 99 // 100] / 1000:.0f} us for 1 in 100")
