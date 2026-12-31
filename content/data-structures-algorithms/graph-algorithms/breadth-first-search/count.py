"""Compiles count.c with graph.h and runs it. python3 count.py rings | meet"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

here = Path(__file__).parent
if len(sys.argv) != 2 or sys.argv[1] not in ('rings', 'meet'):
    sys.exit("usage: python3 count.py rings | meet")
cc = ["xcrun", "--sdk", "macosx", "cc"] if shutil.which("xcrun") else ["cc"]
with tempfile.TemporaryDirectory() as folder:
    program = str(Path(folder) / "count")
    subprocess.run(cc + ["-O2", "-I", str(here), "-o", program, str(here / "count.c")], check=True)      # count.c, graph.h
    subprocess.run([program, sys.argv[1]], check=True)
