# Lets clang check the lock order in levels.cpp, without and with the setting that it needs. Run: python3 levels.py
import os, re, shutil, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
clang = ["xcrun", "--sdk", "macosx", "clang++"] if sys.platform == "darwin" else ["clang++"]
if not shutil.which(clang[0]): sys.exit("this program needs clang")
for flags in (["-Wthread-safety"], ["-Wthread-safety", "-Wthread-safety-beta"]):
    text = subprocess.run(clang + ["-fsyntax-only", *flags, here + "/levels.cpp"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True).stdout
    found = re.findall(r"levels\.cpp:(\d+):\d+: warning: (.*)", text)
    print(" ".join(flags) + ":", "; ".join(f"line {n}: {what}" for n, what in found) or "no warning")
