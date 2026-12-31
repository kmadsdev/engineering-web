# Compiles tsearch.c and runs it. python3 tsearch.py
import os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
name = os.path.splitext(os.path.basename(sys.argv[0]))[0] + ".c"
cc = ["xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else ["cc"]
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "program")
    subprocess.run(cc + ["-O2", os.path.join(here, name), "-lm", "-o", program], check=True)
    print(subprocess.run([program], capture_output=True, text=True, check=True, timeout=58).stdout, end="")
