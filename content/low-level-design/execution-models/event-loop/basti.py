# Starts basti.js. Run: python3 basti.py        (needs Node.js)
import shutil
import subprocess
import sys

node = shutil.which("node") or sys.exit("This program needs Node.js, from nodejs.org.")
sys.exit(subprocess.run([node, "basti.js"], timeout=60).returncode)
