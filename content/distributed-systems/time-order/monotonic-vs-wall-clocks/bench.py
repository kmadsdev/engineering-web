# Price and smallest step of each clock on this Mac. Run: python3 bench.py
# The C part compiles clocks.c in a folder of its own. It needs macOS and Apple's command line tools.
import os, subprocess, sys, tempfile, time, timeit
here = os.path.dirname(os.path.abspath(__file__))
def c_part(d):
    if sys.platform != "darwin": return print("C part left out: it needs macOS\n")
    if subprocess.run(["xcode-select", "-p"], capture_output=True).returncode: return print("C part left out: no compiler\n")
    subprocess.run(["xcrun", "--sdk", "macosx", "cc", "-O2", os.path.join(here, "clocks.c"), "-o", d + "/clocks"], check=True)
    print(subprocess.run([d + "/clocks"], capture_output=True, text=True, check=True).stdout)
with tempfile.TemporaryDirectory() as d: c_part(d)
for name in ("time", "monotonic", "perf_counter"):
    i = time.get_clock_info(name)
    ns = min(timeit.repeat(getattr(time, name), number=200_000, repeat=5)) / 200_000 * 1e9
    print(f"Python time.{name + '()':15s}{ns:5.0f} ns   can be set: {str(i.adjustable):5s}  {i.implementation}")
