"""Compiles one of the three measuring programs in C and runs it. Run: python3 measure.py visit | order | rows"""
import os, subprocess, sys, tempfile
if len(sys.argv) != 2 or sys.argv[1] not in ("visit", "order", "rows"):
    sys.exit(__doc__)
source = os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[1] + ".c")
with tempfile.TemporaryDirectory() as folder:
    exe = os.path.join(folder, "run")
    subprocess.run(["xcrun", "--sdk", "macosx", "cc", "-O2", "-o", exe, source], check=True)
    print(subprocess.run([exe], check=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True).stdout, end="")
