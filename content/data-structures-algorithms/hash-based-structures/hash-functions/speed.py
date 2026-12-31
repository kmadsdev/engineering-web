# Compiles speed.c in a temporary folder and runs it. Run: python3 speed.py
import os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "speed")
    subprocess.run(["/usr/bin/xcrun", "--sdk", "macosx", "cc", "-O2", "-o", program, os.path.join(here, "speed.c")], check=True, timeout=60)
    out = subprocess.run([program], capture_output=True, text=True, check=True, timeout=50).stdout
check, table = out.split("\n", 1)
assert check == "check a129ca6149be45e5 cbf43926 af63dc4c8601ec8c 409638ee2bde459", check
sys.stdout.write(table)
