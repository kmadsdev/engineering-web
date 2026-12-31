# Times behind the page: python3 bench.py grow, middle or sums. Needs a C++ compiler, compiles bench.cpp.
import os, shutil, subprocess, sys, tempfile

what = sys.argv[1] if len(sys.argv) == 2 else ""
if what not in ("grow", "middle", "sums"):
    sys.exit("usage: python3 bench.py grow | middle | sums")
here = os.path.dirname(os.path.abspath(__file__))
compiler = ["xcrun", "--sdk", "macosx", "c++"] if shutil.which("xcrun") else ["c++"]
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "bench")
    subprocess.run(compiler + ["-std=c++20", "-O2", os.path.join(here, "bench.cpp"), "-o", program], check=True)
    env = {k: v for k, v in os.environ.items() if not k.startswith("Malloc")}      # the allocator as every program finds it
    subprocess.run([program, what], check=True, timeout=60, env=env)
