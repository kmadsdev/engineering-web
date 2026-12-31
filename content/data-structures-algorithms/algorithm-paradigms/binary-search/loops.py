# The machine code of the two loops: python3 loops.py
import os, re, subprocess, tempfile
env = dict(os.environ, SDKROOT=subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip())
here = os.path.dirname(os.path.abspath(__file__))
source = f'''#include "{here}/search.h"
int nothing(void) {{ return 0; }}
int with_branch(const u64 *a, size_t n, u64 x) {{ return branchy(a, n, x); }}
int plain(const u64 *a, size_t n, u64 x) {{     // the textbook loop as people write it, without the empty asm
    size_t lo = 0, len = n;
    while (len > 0) {{ size_t half = len / 2; if (a[lo + half] < x) {{ lo += half + 1; len -= half + 1; }} else len = half; }}
    return lo < n && a[lo] == x;
}}'''
with tempfile.TemporaryDirectory() as box:
    open(box + "/l.c", "w").write(source)
    subprocess.run(["cc", "-O2", "-w", "-c", "-o", box + "/l.o", box + "/l.c"], check=True, env=env)
    text = subprocess.run(["objdump", "-d", "--no-show-raw-insn", box + "/l.o"], capture_output=True, text=True, env=env).stdout
for name, title in ("_with_branch", "with a branch"), ("_plain", "the textbook loop, left to the compiler"):
    body = text.split(f"<{name}>:")[1].split("\n\n")[0].strip().split("\n")
    rows = [re.sub(r"\s+", " ", line.split(":", 1)[1].split("<")[0]).strip() for line in body]
    at = [int(line.split(":")[0], 16) for line in body]
    # the loop: from the target of the last backward jump to that jump
    back = [(int(re.search(r"0x([0-9a-f]+)", r)[1], 16), a) for r, a in zip(rows, at) if r.startswith(("b", "cb", "tb")) and "0x" in r and int(re.search(r"0x([0-9a-f]+)", r)[1], 16) <= a]
    start, end = min(s for s, _ in back), max(e for _, e in back)
    print(title)
    for r, a in zip(rows, at):
        if start <= a <= end:
            print(f"  {a - start:2x}  " + re.sub(r"0x[0-9a-f]+$", lambda m: f"to {int(m[0], 16) - start:x}" if r[0] in "bc" and r[1] in ".b " else m[0], r))
