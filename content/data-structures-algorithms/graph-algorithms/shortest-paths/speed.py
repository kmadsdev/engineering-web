"""Compiles speed.c and runs it. Needs a C compiler. python3 speed.py"""
import os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "speed")
    cc = ["xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else ["cc"]
    subprocess.run(cc + ["-O2", "-o", program, os.path.join(here, "speed.c")], check=True)
    sys.exit(subprocess.run([program], timeout=60).returncode)
