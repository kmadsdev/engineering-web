# Compiles speed.c into a temporary folder and runs it: about 15 seconds, 250 MB of memory. Run: python3 speed.py [count]
import os
import subprocess
import sys
import tempfile

if sys.argv[1:] not in ([], ["count"]):
    sys.exit("usage: python3 speed.py [count]")

here = os.path.dirname(os.path.abspath(__file__))
compiler = ["/usr/bin/xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else ["cc"]
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "speed")
    subprocess.run([*compiler, "-O2", "-o", program, os.path.join(here, "speed.c"), "-lm"], check=True, timeout=60)
    sys.exit(subprocess.run([program, *sys.argv[1:]], timeout=120).returncode)
