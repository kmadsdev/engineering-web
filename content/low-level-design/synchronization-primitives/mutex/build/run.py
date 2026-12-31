"""Compiles a C program and runs it. Run: python3 run.py step1.c [arguments]"""
import os, pathlib, subprocess, sys, tempfile

SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"      # only for Macs whose compiler is older than macOS
if os.path.isdir(SDK): os.environ["SDKROOT"] = SDK

def run(source, *arguments, options=("-O2",), seconds=60):
    with tempfile.TemporaryDirectory() as folder:
        program = os.path.join(folder, "program")
        if subprocess.run(["cc", *options, "-pthread", "-o", program, str(source)]).returncode:
            sys.exit("The compiler refused it.")
        return subprocess.run([program, *arguments], timeout=seconds).returncode

if __name__ == "__main__":
    here = pathlib.Path(__file__).resolve().parent
    if len(sys.argv) < 2 or sys.argv[1] not in ("step1.c", "step2.c", "step3.c", "step4.c", "exercise2.c"):
        sys.exit("Name a program: step1.c, step2.c, step3.c, step4.c or exercise2.c")
    sys.exit(run(here / sys.argv[1], *sys.argv[2:]))
