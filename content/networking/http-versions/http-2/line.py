# Starts line.mjs with Node.js. Run: python3 line.py bytes (or: window, flood, small)
import pathlib
import shutil
import subprocess
import sys

node = shutil.which("node") or "/opt/homebrew/bin/node"
mode = sys.argv[1] if len(sys.argv) > 1 else "bytes"
sys.exit(subprocess.run([node, str(pathlib.Path(__file__).resolve().parent / "line.mjs"), mode], timeout=60).returncode)
