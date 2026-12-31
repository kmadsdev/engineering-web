# Starts a JavaScript file of this folder with Node: python3 run.py step1 does the same as node step1.js
import pathlib
import shutil
import subprocess
import sys

node = shutil.which("node") or sys.exit("These programs need Node.js, from nodejs.org.")
files = sorted(p.stem for p in pathlib.Path(__file__).parent.glob("*.js"))   # step1.js step2.js step3.js step4.js rules.js
if len(sys.argv) < 2 or sys.argv[1] not in files:
    sys.exit("Say which one: " + ", ".join(files))
sys.exit(subprocess.run([node, sys.argv[1] + ".js", *sys.argv[2:]], cwd=pathlib.Path(__file__).parent, timeout=20).returncode)
