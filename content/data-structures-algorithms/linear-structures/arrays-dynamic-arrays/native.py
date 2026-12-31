# Compiles native.cpp and runs one part of it: python3 native.py move, bytes, stale, unwatched, cut or caps
import os, re, shutil, subprocess, sys, tempfile

what = sys.argv[1] if len(sys.argv) == 2 else ""
if what not in ("move", "bytes", "stale", "unwatched", "cut", "caps"):
    sys.exit("usage: python3 native.py move | bytes | stale | unwatched | cut | caps")
here = os.path.dirname(os.path.abspath(__file__))
compiler = ["xcrun", "--sdk", "macosx", "c++"] if shutil.which("xcrun") else ["c++"]
sanitizer = ["-fsanitize=address", "-g"] if what == "stale" else []
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "native")
    subprocess.run(compiler + ["-std=c++20", "-O1", *sanitizer, os.path.join(here, "native.cpp"), "-o", program], check=True)
    env = dict(os.environ, ASAN_OPTIONS="abort_on_error=0")
    run = subprocess.run([program, what], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=60, env=env)
if what == "stale":                       # the report has 60 lines and new addresses each time: print the ones that speak
    for line in run.stdout.splitlines():
        if re.search(r"ERROR|^READ|is located|^freed|^previously| in stale", line):
            print(re.sub(r"0x[0-9a-f]+", "0x...", re.sub(r"\S*/|==\d+==|\(native.*|\+0x\w+", "", line)).rstrip())
else:
    print(run.stdout, end="")
