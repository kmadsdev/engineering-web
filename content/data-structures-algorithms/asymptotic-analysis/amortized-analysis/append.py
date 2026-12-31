# append.py: builds append.c in a folder of its own and runs it. Run: python3 append.py   (macOS with its developer tools)
import os
import subprocess
import tempfile

here = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "append")
    subprocess.run(["xcrun", "--sdk", "macosx", "cc", "-O2", "-o", program, os.path.join(here, "append.c")], check=True)
    subprocess.run([program], check=True)
