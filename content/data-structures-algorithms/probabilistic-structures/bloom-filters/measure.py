# Compiles measure.c into a temporary folder and runs it. Run: python3 measure.py bits | hashes | fill | few | blocked
import os
import subprocess
import sys
import tempfile

here = os.path.dirname(os.path.abspath(__file__))
compiler = ["/usr/bin/xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else ["cc"]
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "measure")
    subprocess.run([*compiler, "-O2", "-o", program, os.path.join(here, "measure.c"), "-lm"], check=True, timeout=60)
    sys.exit(subprocess.run([program, *sys.argv[1:]], timeout=60).returncode)
