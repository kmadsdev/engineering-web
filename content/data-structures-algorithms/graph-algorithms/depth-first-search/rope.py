# How long the rope gets, or how long the walk takes. python3 rope.py count, python3 rope.py time
import subprocess, sys, tempfile
from os.path import abspath, dirname, join

if sys.argv[1:] not in (["count"], ["time"]):
    sys.exit("usage: python3 rope.py count | time")
source = join(dirname(abspath(__file__)), "walk.c")
with tempfile.TemporaryDirectory() as folder:
    program = join(folder, "walk")
    subprocess.run(["xcrun", "--sdk", "macosx", "cc", "-O2", "-o", program, source], check=True)
    out = subprocess.run([program, sys.argv[1]], capture_output=True, text=True, check=True, timeout=60).stdout
rows = [line.split(",") for line in out.splitlines()]
if sys.argv[1] == "count":
    print("shape    vertices      edges      calls   own rope       pile      queue")
    for i in range(0, 16, 4):
        r = rows[i]
        print(f"{r[0]:7}{int(r[2]):10,} {int(r[3]):10,}", *(f"{int(x[4]):10,}" for x in rows[i:i + 4]))
    frame = int(rows[0][5])
    print(f"one call takes {frame} bytes of the stack here: 8 MiB hold {8 * 2**20 // frame:,} calls, 512 KiB {2**19 // frame:,}")
else:
    print("ms       calls   own rope     pile    queue   queue that waits")
    for i in range(0, 20, 5):
        print(f"{rows[i][0]:7}", *(f"{float(x[2]):6.1f}  " for x in rows[i:i + 5]))
    print(f"the looks of the random graph alone, row after row: {float(rows[20][2]):.1f} ms")
