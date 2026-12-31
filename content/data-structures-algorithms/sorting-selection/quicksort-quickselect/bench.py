# Builds splits.c in a temporary folder and starts it. python3 bench.py test | share | sort | block | code
import pathlib
import re
import subprocess
import sys
import tempfile

here = pathlib.Path(__file__).resolve().parent
word = sys.argv[1] if len(sys.argv) == 2 else ""
if word not in ("test", "share", "sort", "block", "code"):
    sys.exit("one of: test share sort block code")
with tempfile.TemporaryDirectory() as d:
    program = f"{d}/splits"
    extra = {"block": ["-DB=8", "-DSHOW"], "test": ["-fsanitize=address,undefined"], "code": ["-fno-unroll-loops"]}.get(word, [])
    subprocess.run(["xcrun", "--sdk", "macosx", "cc", "-O2", "-w", *extra, "-o", program, str(here / "splits.c")], check=True)
    if word == "code":
        text = subprocess.run(["xcrun", "objdump", "-d", "--no-show-raw-insn", program], capture_output=True, text=True, check=True).stdout
        for name in ("one_hand", "one_hand_no_jump"):
            lines = re.search(rf"<_{name}>:\n(.*?)\n\n", text + "\n\n", re.S).group(1).splitlines()
            lines = [(int(a, 16), code.split(";")[0].expandtabs(8).split()) for a, code in (x.split(":", 1) for x in lines)]
            back = [(a, int(c[-2], 16)) for a, c in lines if c[0].startswith("b") and len(c) > 2 and int(c[-2], 16) < a]
            first, last = min(t for a, t in back), max(a for a, t in back)      # the loop: from its first line to its last jump back
            places = [a for a, c in lines]
            print(f"{name}, for each key:")
            for a, c in lines:
                if first <= a <= last:
                    if c[-1].startswith("<"):
                        c = c[:-2] + [f"-> line {places.index(int(c[-2], 16)) - places.index(first) + 1}"]
                    print(f"  {places.index(a) - places.index(first) + 1:2}  {c[0]:5} {' '.join(c[1:])}")
    else:
        sys.exit(subprocess.run([program, word]).returncode)
