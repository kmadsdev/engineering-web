"""Compiles a C program and runs it. Run: python3 run.py step1.c [arguments]"""
import os, pathlib, shutil, subprocess, sys, tempfile

COMPILER = ["xcrun", "--sdk", "macosx", "cc"] if shutil.which("xcrun") else ["cc"]      # on a Mac, or anywhere else

def run(source, *arguments, seconds=60):
    with tempfile.TemporaryDirectory() as folder:
        program = os.path.join(folder, "program")
        if subprocess.run([*COMPILER, "-O2", "-pthread", "-o", program, str(source)]).returncode:
            sys.exit("The compiler refused it.")
        return subprocess.run([program, *arguments], timeout=seconds).returncode

if __name__ == "__main__":
    here = pathlib.Path(__file__).resolve().parent
    names = sorted(p.name for p in here.glob("*.c"))
    if len(sys.argv) < 2 or sys.argv[1] not in names: sys.exit("Name a program: " + ", ".join(names))
    sys.exit(run(here / sys.argv[1], *sys.argv[2:]))
