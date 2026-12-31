# What each word costs in nanoseconds on this computer.   python3 cost.py alone | crowd | sign      (starts cost.c)
import os, shutil, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
if sys.argv[1:] not in (["alone"], ["crowd"], ["sign"]): sys.exit("say alone, crowd or sign")
cc = ["xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else [shutil.which("cc") or sys.exit("this needs a C compiler"), "-pthread"]
with tempfile.TemporaryDirectory() as home:
    subprocess.run(cc + ["-O2", "-o", home + "/cost", here + "/cost.c"], check=True)
    sys.exit(subprocess.run([home + "/cost", sys.argv[1]], timeout=60).returncode)
