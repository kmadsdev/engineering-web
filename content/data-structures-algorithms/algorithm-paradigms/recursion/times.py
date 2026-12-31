# Two measurements: when each call for the zoo's real folders starts and answers, and what a call costs in C (calls.c). python3 times.py
import os, subprocess, sys, tempfile, time
SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
if os.path.isdir(SDK): os.environ["SDKROOT"] = SDK        # on this Mac the newest SDK breaks cc
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "build"))
from step1 import ZOO
from step6 import build

ORDER = ["birds", "parrots", "owls", "reptiles", "tortoises", "goats"]        # the order in which Nadia asks
events = []                                              # (time, folder, calls open, answer)
def count(folder, level=1):
    events.append((time.perf_counter_ns(), os.path.basename(folder), level, None))
    total = 0
    for entry in sorted(os.scandir(folder), key=lambda e: e.name in ORDER and ORDER.index(e.name)):
        total += count(entry.path, level + 1) if entry.is_dir() else 1
    events.append((time.perf_counter_ns(), os.path.basename(folder), level, total))
    return total

with tempfile.TemporaryDirectory() as home:
    build(ZOO, home + "/zoo")
    runs = []
    for _ in range(300):                                 # the fastest of 300 runs, so everything is in memory
        events = []
        assert count(home + "/zoo") == 30
        runs.append(events)
    subprocess.run(["cc", "-O2", os.path.join(here, "calls.c"), "-o", home + "/calls"], check=True)
    in_c = subprocess.run([home + "/calls"], capture_output=True, text=True, check=True, timeout=30).stdout
best = min(runs, key=lambda e: e[-1][0] - e[0][0])
print("   time   calls open")
for when, name, level, answer in best:
    print(f"{(when - best[0][0]) / 1000:6.1f} us  {'*' * level:4} {name} {'starts' if answer is None else f'answers {answer}'}")
print(in_c, end="")
