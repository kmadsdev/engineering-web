# Compiles sum.cpp and measures: python3 sum.py orders or third
import os, shutil, subprocess, sys, tempfile
what = sys.argv[1] if len(sys.argv) == 2 else ""
if what not in ("orders", "third"):
    sys.exit("usage: python3 sum.py orders | third")
here = os.path.dirname(os.path.abspath(__file__))
compiler = ["xcrun", "--sdk", "macosx", "c++"] if shutil.which("xcrun") else ["c++"]
with tempfile.TemporaryDirectory() as folder:
    subprocess.run(compiler + ["-std=c++20", "-O2", os.path.join(here, "sum.cpp"), "-o", folder + "/sum"], check=True)
    sys.exit(subprocess.run([folder + "/sum", what], timeout=60).returncode)
