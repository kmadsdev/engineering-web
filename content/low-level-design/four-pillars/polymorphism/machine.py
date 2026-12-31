# Machine code of one function of machine.cpp: python3 machine.py choose. Words of its own: loop, sizes
import re, sys, tempfile
from tools import out
with tempfile.TemporaryDirectory() as folder:
    out("clang++", "-std=c++17", "-O2", "-c", "machine.cpp", "-o", folder + "/code.o")
    text = out("objdump", "-d", "--no-show-raw-insn", "--demangle", folder + "/code.o")
parts = {}
for block in text.split("\n\n"):
    heads = list(re.finditer(r"^[0-9a-f]+ <(.+)>:$", block, re.M))
    if heads: parts[heads[-1][1]] = [re.sub(r"0x\w+ <.*\+0x(\w+)>", lambda m: f"to {int(m[1], 16)}", l.split(":", 1)[1]).split() for l in block[heads[-1].end():].splitlines() if ":" in l]
what = sys.argv[1] if len(sys.argv) == 2 else ""
if what == "loop":                                            # only the part that runs once per pen
    code = next(c for n, c in parts.items() if n.startswith("one_loop("))
    first, last = (next(i for i, l in enumerate(code) if l[0] == op) for op in ("ldr", "b.ne"))
    for line in code[first:last + 1]: print(f"{line[0]:5} {' '.join(line[1:]) if line[0] != 'b.ne' else 'to the first line'}")
    sys.exit()
if what == "sizes":
    for name, code in parts.items():
        if "loop" in name: print(f"{4 * len(code):4} bytes  {name.replace('double ', '')}")
elif any(n.startswith(what + "(") for n in parts):
    for i, line in enumerate(next(c for n, c in parts.items() if n.startswith(what + "("))): print(f"{4 * i:4}  {line[0]:6} {' '.join(line[1:])}")
else: sys.exit("say what: loop, open_class, final_class, choose, one_loop or sizes")
