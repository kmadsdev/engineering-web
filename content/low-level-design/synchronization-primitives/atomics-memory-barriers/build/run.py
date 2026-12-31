# Compiles one step and runs it.   python3 run.py step3.c WORD=relaxed old
import os, platform, shutil, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
mac, arm = sys.platform == "darwin", platform.machine() in ("arm64", "aarch64")
cc = ["xcrun", "--sdk", "macosx", "cc"] if mac else [shutil.which("cc") or sys.exit("this needs a C compiler"), "-pthread"]
if len(sys.argv) < 2 or not os.path.isfile(os.path.join(here, sys.argv[1])): sys.exit("say which step, such as step1.c")
flags, source = [], open(os.path.join(here, sys.argv[1])).read()
for word in sys.argv[2:]:
    if word == "old" and arm:                   # adding as a loop of two instructions, as before ARMv8.1
        flags += ["-Xclang", "-target-feature", "-Xclang", "-lse"] if mac else ["-march=armv8-a", "-mno-outline-atomics"]
    elif "=" in word and "#ifndef " + word.split("=")[0] + "\n" in source: flags.append("-D" + word)
    else: sys.exit(f"{word}: this step has no such switch")
with tempfile.TemporaryDirectory() as home:
    built = subprocess.run(cc + ["-O2", "-Wall", *flags, "-o", home + "/step", os.path.join(here, sys.argv[1])])
    sys.exit(built.returncode or subprocess.run([home + "/step"], timeout=60).returncode)
