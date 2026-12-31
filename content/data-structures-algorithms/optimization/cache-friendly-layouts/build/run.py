"""Compiles one step and runs it. Run: python3 run.py step1, and with another desk: python3 run.py step1 LINE=128"""
import os
import re
import subprocess
import sys
import tempfile

here = os.path.dirname(os.path.abspath(__file__))
steps = sorted(f[:-2] for f in os.listdir(here) if f.endswith(".c"))
name, options = (sys.argv + [""])[1], sys.argv[2:]
if name not in steps or not all(re.fullmatch(r"(LINE|SETS|WAYS)=[1-9][0-9]{0,4}", o) for o in options):
    sys.exit(__doc__ + "\nSteps: " + ", ".join(steps))
compiler = ["xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else ["cc"]
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, name)
    subprocess.run(compiler + ["-O2", "-std=c11", "-D_POSIX_C_SOURCE=200809L", "-w", "-o", program, os.path.join(here, name + ".c")]
                   + ["-D" + o for o in options], check=True)
    sys.exit(subprocess.run([program]).returncode)
