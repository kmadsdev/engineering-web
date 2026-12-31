# Starts outcomes.js with Node. Run: python3 outcomes.py          python3 outcomes.py 40
import shutil
import subprocess
import sys

node = shutil.which("node") or sys.exit("This program needs Node.js, from nodejs.org.")
sys.exit(subprocess.run([node, "outcomes.js", *sys.argv[1:]], timeout=30).returncode)
