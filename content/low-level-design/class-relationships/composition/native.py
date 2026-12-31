# Compiles order.cpp and runs one part of it: python3 native.py bytes, third, stale, unwatched, rows, shallow or rows-shallow
import os, re, shutil, subprocess, sys, tempfile

what = sys.argv[1] if len(sys.argv) == 2 else ""
if what not in ("bytes", "third", "stale", "unwatched", "rows", "shallow", "rows-shallow"):
    sys.exit("usage: python3 native.py bytes | third | stale | unwatched | rows | shallow | rows-shallow")
here = os.path.dirname(os.path.abspath(__file__))
compiler = ["xcrun", "--sdk", "macosx", "c++"] if shutil.which("xcrun") else ["c++"]
flags = ["-fsanitize=address", "-g"] if what not in ("bytes", "third", "unwatched") else []
if what.endswith("shallow"):
    flags.append("-DSHALLOW")
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "order")
    subprocess.run(compiler + ["-std=c++20", "-O1", *flags, os.path.join(here, "order.cpp"), "-o", program], check=True)
    env = dict(os.environ, ASAN_OPTIONS="abort_on_error=0")
    run = subprocess.run([program, what], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=60, env=env)
if what in ("stale", "shallow", "rows-shallow"):          # the report has 60 lines and new addresses each time: print the ones that speak
    for line in run.stdout.splitlines():
        if re.search(r"copied|ERROR|^READ|is located", line):
            line = re.sub(r"\S*/|==\d+==|\(order.*|\+0x\w+", "", line)
            print(re.sub(r"0x[0-9a-f]+", "0x...", line).rstrip())
else:
    print(run.stdout, end="")
