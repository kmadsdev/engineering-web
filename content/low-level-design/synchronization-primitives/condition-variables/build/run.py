"""Compiles a C program of this page and runs it. Run: python3 run.py ../gap.c"""
import os, shutil, subprocess, sys, tempfile

COMPILER = ["xcrun", "--sdk", "macosx", "cc"] if shutil.which("xcrun") else ["cc"]      # on a Mac, or anywhere else

def run(source, *arguments, options=("-O2",), seconds=60):
    with tempfile.TemporaryDirectory() as folder:
        program = os.path.join(folder, "program")
        if subprocess.run([*COMPILER, *options, "-pthread", "-o", program, str(source)]).returncode:
            sys.exit("The compiler refused it.")
        return subprocess.run([program, *arguments], timeout=seconds).returncode

if __name__ == "__main__":
    if len(sys.argv) < 2 or not os.path.exists(sys.argv[1]):
        print("Name a C program, such as ../gap.c")
    else:
        sys.exit(run(sys.argv[1], *sys.argv[2:]))
