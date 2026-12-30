"""Starts repeat_lab.mjs, which asks Node.js itself. Run: python3 clients.py redirects, or python3 clients.py broken   (needs Node.js)"""
import os, pathlib, shutil, subprocess, sys
node = shutil.which("node", path=os.environ.get("PATH", "") + ":/opt/homebrew/bin:/usr/local/bin")
if not node:
    sys.exit("this program needs Node.js (nodejs.org)")
lab = pathlib.Path(__file__).resolve().parent / "repeat_lab.mjs"
lines = subprocess.run([node, str(lab)], capture_output=True, text=True, timeout=30, check=True).stdout.splitlines()
for line in lines:
    if line[:3].isdigit() == (sys.argv[1:] != ["broken"]):
        print(line)
