# Compiles one C program of this folder and runs it: python3 run.py step1
# Programs: step1.c step2.c step3.c step4.c ex1.c ex2.c ex3.c, with pens.h shapes.h triangle.h checks.h
import os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
programs = sorted(f[:-2] for f in os.listdir(here) if f.endswith(".c"))
if len(sys.argv) != 2 or sys.argv[1] not in programs: sys.exit("say which one: " + ", ".join(programs))
SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
if os.path.exists(SDK): os.environ["SDKROOT"] = SDK          # the newest SDK on the Mac used here doesn't fit its linker
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "program")
    if subprocess.run(["cc", "-std=c11", "-Wall", "-Wextra", "-Wno-unused-const-variable", "-Wno-unused-function", "-O1", os.path.join(here, sys.argv[1] + ".c"), "-o", program, "-lm"]).returncode: sys.exit("cc refused it")
    sys.exit(subprocess.run([program], timeout=10).returncode)
