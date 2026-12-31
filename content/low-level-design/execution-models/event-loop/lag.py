# Starts lag.js. Run: python3 lag.py sizes        or: python3 lag.py cures        (needs Node.js)
import shutil
import subprocess
import sys

node = shutil.which("node") or sys.exit("This program needs Node.js, from nodejs.org.")
sys.exit(subprocess.run([node, "--expose-gc", "lag.js", *sys.argv[1:]], timeout=60).returncode)
