# Builds box.c without and with the two words, and runs both. Run: python3 step5.py      Needs a C compiler
import os, platform, shutil, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
cc = ["xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else [shutil.which("cc") or sys.exit("no C compiler found"), "-pthread"]
print("processor:", platform.machine())
with tempfile.TemporaryDirectory() as home:
    for name, words in (("no words", []), ("release and acquire", ["-DWORDS"])):
        subprocess.run(cc + ["-O2", *words, "-o", home + "/box", here + "/box.c"], check=True)
        runs = [int(subprocess.run([home + "/box"], capture_output=True, timeout=30, check=True).stdout) for _ in range(5)]
        print(f"{name:20} flag up, slip too old: {min(runs):9,} to {max(runs):9,} of 2,000,000 looks, 5 runs")
