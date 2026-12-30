# Starts one of the programs of this folder with Node, and ends it again. Run: python3 run.py step1
import atexit, os, shutil, signal, subprocess, sys

node = shutil.which("node", path=os.environ.get("PATH", "") + ":/opt/homebrew/bin:/usr/local/bin")
if not node:
    sys.exit("These programs need Node.js 22 or later: https://nodejs.org")
if len(sys.argv) < 2:
    sys.exit("Which one? For example: python3 run.py step1")
here = os.path.dirname(os.path.abspath(__file__))
if not os.path.exists(os.path.join(here, sys.argv[1] + ".mjs")):
    sys.exit(f"There is no {sys.argv[1]}.mjs here")
child = subprocess.Popen([node, os.path.join(here, sys.argv[1] + ".mjs"), *sys.argv[2:]])
atexit.register(child.kill)                                  # nothing stays behind, whatever happens here
signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
try:
    sys.exit(child.wait(timeout=40))
except subprocess.TimeoutExpired:
    sys.exit("stopped after 40 s")
