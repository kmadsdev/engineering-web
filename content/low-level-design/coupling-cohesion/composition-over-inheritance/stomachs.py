# Compiles stomachs.cpp, runs it, and asks for "the" stomach.
import os, re, shutil, subprocess, tempfile
source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "stomachs.cpp")
compiler = ["xcrun", "--sdk", "macosx", "c++"] if shutil.which("xcrun") else ["c++"]
with tempfile.TemporaryDirectory() as d:
    program = os.path.join(d, "stomachs")
    subprocess.run([*compiler, "-std=c++17", "-Wall", source, "-o", program], check=True)
    print(subprocess.run([program], capture_output=True, text=True, check=True).stdout, end="")
    asked = subprocess.run([*compiler, "-std=c++17", "-DASK", "-fsyntax-only", source], capture_output=True, text=True)
    print("w.stomach:", re.search(r"error: (.*?)(:|$)", asked.stderr, re.M).group(1))
