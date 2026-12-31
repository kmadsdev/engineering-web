# Starts order.js ten times, and prints the order only where all ten runs agree with the documentation.
# Run: python3 order.py        (needs Node.js)
import json
import shutil
import subprocess
import sys

node = shutil.which("node") or sys.exit("This program needs Node.js, from nodejs.org.")
runs = [json.loads(subprocess.run([node, "order.js"], capture_output=True, text=True, timeout=20, check=True).stdout)
        for _ in range(10)]

START = ["the script itself", "nextTick", "promise"]
INSIDE = ["the callback itself", "nextTick", "promise", "setImmediate", "setTimeout 0"]
for script, inside in runs:
    assert script[:3] == START and sorted(script[3:]) == ["setImmediate", "setTimeout 0"], script
    assert inside == INSIDE, inside
print("asked for in the script:           ", " > ".join(START), "> the other two, in no promised order")
print("asked for in the callback of a file:", " > ".join(INSIDE))
