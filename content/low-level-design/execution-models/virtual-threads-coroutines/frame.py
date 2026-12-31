# Compiles and starts frame.cpp. Run: python3 frame.py
import os
import subprocess
import sys
import tempfile

here = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as folder:
    exe = os.path.join(folder, "frame")
    cc = ["xcrun", "--sdk", "macosx", "c++"] if sys.platform == "darwin" else ["c++"]
    subprocess.run(cc + ["-std=c++20", "-O2", "-o", exe, os.path.join(here, "frame.cpp")], check=True)
    sys.stdout.write(subprocess.run([exe], capture_output=True, text=True, check=True, timeout=10).stdout)
