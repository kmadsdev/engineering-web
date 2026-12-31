"""Compiles speed.c with graph.h and runs it. python3 speed.py marks | rings"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

here = Path(__file__).parent
if len(sys.argv) != 2 or sys.argv[1] not in ('marks', 'rings'):
    sys.exit("usage: python3 speed.py marks | rings")
cc = ["xcrun", "--sdk", "macosx", "cc"] if shutil.which("xcrun") else ["cc"]
with tempfile.TemporaryDirectory() as folder:
    program = str(Path(folder) / "speed")
    subprocess.run(cc + ["-O2", "-I", str(here), "-o", program, str(here / "speed.c")], check=True)      # speed.c, graph.h
    subprocess.run([program, sys.argv[1]], check=True)
