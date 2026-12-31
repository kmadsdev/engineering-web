# Lets the real tcpdump read the two files of step 3. Reading a file needs no administrator rights.
# Run: python3 lines.py client 1 7        (lines 1 to 7 of the client's file; server works too)
import os
import subprocess
import sys
import tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
from step3 import both, download

if len(sys.argv) != 4 or sys.argv[1] not in ("client", "server") or not all(w.isascii() and w.isdigit() for w in sys.argv[2:]):
    sys.exit("python3 lines.py client|server FIRST LAST")
with tempfile.TemporaryDirectory() as folder:
    both(folder, download())
    command = ["tcpdump", "-nn", "-ttttt", "--number", "-r", sys.argv[1] + ".pcap"]
    text = subprocess.run(command, cwd=folder, capture_output=True, text=True).stdout
for line in text.splitlines()[int(sys.argv[2]) - 1:int(sys.argv[3])]:
    print(line.strip().replace(" 00:00:0", "  "))
