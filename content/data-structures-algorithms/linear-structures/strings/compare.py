# Times three ways to compare two tokens, and a million texts against one. Run: python3 compare.py   (compiles compare.c)
import os, shutil, subprocess, tempfile

cc = (["xcrun", "--sdk", "macosx"] if shutil.which("xcrun") else []) + ["cc"]
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "compare")
    source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "compare.c")
    subprocess.run(cc + ["-O2", "-Wall", "-o", program, source], check=True)
    for what in ("token", "prefix"):
        out = subprocess.run([program, what], capture_output=True, text=True, check=True).stdout
        print("ns per comparison")
        for line in out.splitlines():
            first, *rest = line.split(",")
            print(("%-32s" % first + "".join("%20s" % r for r in rest)) if what == "prefix" else ("%-38s" % first + "".join("%10s" % r for r in rest)))
        print()
