# Time per varint, in C on one core. Run: python3 bench.py (needs a C compiler)
import os, re, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, "build"))
from step2 import NEW, encode, order

sdk = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
env = dict(os.environ, SDKROOT=sdk) if os.path.isdir(sdk) else None
with tempfile.TemporaryDirectory() as folder:
    with open(os.path.join(folder, "order.inc"), "w") as f:
        f.write(",".join(map(str, encode(NEW, order))))
    program = os.path.join(folder, "bench")
    subprocess.run(["cc", "-O2", "-I", folder, "-o", program, os.path.join(here, "bench.c")], check=True, env=env)
    text = subprocess.run([program], capture_output=True, text=True, check=True, timeout=50).stdout
print(text, end="")
ns = lambda row: float(re.search(row + r"\s+([\d.]+)", text).group(1))
mean = (ns("all of 1 byte") + ns("all of 2 bytes")) / 2
guess = 2 * (ns("1 or 2 bytes, mixed") - mean)              # every second guess is wrong
print(f"1 or 2 bytes: mean {mean:.2f} ns, extra {guess / 2:.2f} ns, so one wrong guess costs {guess:.1f} ns = {guess * 2.44:.0f} cycles at 2.44 GHz")
