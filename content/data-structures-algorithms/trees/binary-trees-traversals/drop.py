# At which depth does deleting a tree end the program? Compiles drop.cpp and halves the distance. python3 drop.py
# It starts a small program 18 times and crashes it on purpose in about ten of them.
import os, resource, subprocess, tempfile
here = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("SDKROOT", "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk")
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "drop")
    subprocess.run(["c++", "-O2", "-std=c++17", os.path.join(here, "drop.cpp"), "-o", program], check=True)
    def run(way, n):
        return subprocess.run([program, way, str(n)], capture_output=True, text=True, timeout=30)
    works, breaks = 1, 4_000_000
    code = run("chain", breaks).returncode
    while breaks - works > 100:
        middle = (works + breaks) // 2
        if run("chain", middle).returncode == 0: works = middle
        else: breaks = middle
    stack = resource.getrlimit(resource.RLIMIT_STACK)[0]
    print(f"stack {stack // 1024:,} KiB")
    print(f"destructors: a corridor of about {round(works, -2):,} nodes is freed, a longer one ends with signal {-code}")
    print(f"bytes of stack per level: {stack / works:.0f}")
    print("turning, 4,000,000 nodes:", run("turn", 4_000_000).stdout.strip())
