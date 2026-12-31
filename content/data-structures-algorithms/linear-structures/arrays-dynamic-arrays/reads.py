# Reading one array in order and in random order: python3 reads.py. Needs a C++ compiler, compiles reads.cpp.
import os, shutil, subprocess, tempfile

here = os.path.dirname(os.path.abspath(__file__))
compiler = ["xcrun", "--sdk", "macosx", "c++"] if shutil.which("xcrun") else ["c++"]
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "reads")
    subprocess.run(compiler + ["-std=c++20", "-O2", os.path.join(here, "reads.cpp"), "-o", program], check=True)
    subprocess.run([program], check=True, timeout=60)
