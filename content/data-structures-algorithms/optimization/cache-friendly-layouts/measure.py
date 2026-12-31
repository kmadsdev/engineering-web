"""Compiles one measuring program and runs it. Run: python3 measure.py layouts jobs|sizes|check, order stride|walk|ways, matrix product|tiles|sizes|pages|check"""
import os, subprocess, sys, tempfile
WORDS = {"layouts": ("jobs", "sizes", "check"), "order": ("stride", "walk", "ways"), "matrix": ("product", "tiles", "sizes", "pages", "check")}
SOURCES = ("layouts.c", "order.c", "matrix.c", "common.h")
if len(sys.argv) != 3 or sys.argv[2] not in WORDS.get(sys.argv[1], ()):
    sys.exit(__doc__)
here = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as folder:
    exe = os.path.join(folder, "run")
    subprocess.run(["xcrun", "--sdk", "macosx", "cc", "-O2", "-o", exe, os.path.join(here, sys.argv[1] + ".c")], check=True)
    sys.exit(subprocess.run([exe, sys.argv[2]]).returncode)
