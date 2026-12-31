# Compiles bench.c and runs it. python3 bench.py
import os, subprocess, tempfile
here = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("SDKROOT", "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk")
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "bench")
    subprocess.run(["cc", "-O2", os.path.join(here, "bench.c"), "-o", program], check=True)
    print(subprocess.run([program], capture_output=True, text=True, check=True, timeout=55).stdout, end="")
