# Stops frame.c in the debugger while the owls are counted and prints the stack as it is. python3 frame.py (macOS, needs cc and lldb)
import os, re, subprocess, tempfile

SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
if os.path.isdir(SDK): os.environ["SDKROOT"] = SDK        # on this Mac the newest SDK breaks cc
here = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory(dir="/tmp") as folder:              # a path of the same length everywhere, or the addresses move
    program = os.path.join(folder, "frame")
    subprocess.run(["cc", "-O0", "-g", os.path.join(here, "frame.c"), "-o", program], check=True)
    steps = ["b count", "run", "c", "c", "c", "next", "next", "bt", "memory read -fx -s8 -c18 $sp"]
    out = subprocess.run(["lldb", "-b", "-O", "settings set target.inherit-env false", *[word for step in steps for word in ("-o", step)], program], capture_output=True, text=True).stdout
trace = [line.strip(" *") for line in out[out.index("(lldb) bt"):].splitlines() if "frame #" in line]
print("\n".join(trace[:4]))
print("\n".join(line for line in out[out.index("(lldb) memory read"):].splitlines() if re.match("0x[0-9a-f]+:", line)))
