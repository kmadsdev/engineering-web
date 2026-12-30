# Bytes of header lines, plain and with HPACK. Run: python3 overhead.py order   or   python3 overhead.py page   (needs Node.js)
import pathlib, shutil, subprocess, sys

here = pathlib.Path(__file__).with_name("overhead.mjs")
print(subprocess.run([shutil.which("node") or "/opt/homebrew/bin/node", str(here), *sys.argv[1:2]], capture_output=True, text=True, check=True, timeout=60).stdout, end="")
