# Starts together.js with Node. Run: python3 together.py          python3 together.py 200
import shutil
import subprocess
import sys

node = shutil.which("node") or sys.exit("This program needs Node.js, from nodejs.org.")
sys.exit(subprocess.run([node, "together.js", *sys.argv[1:]], timeout=60).returncode)
