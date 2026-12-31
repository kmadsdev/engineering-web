"""Builds cross.c, memory.c or gta.c with cc -O2 in a temporary folder and runs it. Run: python3 bench.py cross | memory | gta"""
import os, pathlib, subprocess, sys, tempfile

if len(sys.argv) != 2 or sys.argv[1] not in ("cross", "memory", "gta"):
    sys.exit("say cross, memory or gta")
here = pathlib.Path(__file__).resolve().parent
sdk = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
if os.path.exists(sdk):
    os.environ.setdefault("SDKROOT", sdk)
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, sys.argv[1])
    subprocess.run(["cc", "-O2", "-o", program, str(here / (sys.argv[1] + ".c"))], check=True)
    subprocess.run([program], check=True)
