# The 16 bytes of an interface value (iface.c), or the machine code of a call through it (iface.h).
# python3 iface.py [code]
import re, sys, tempfile
from compiler import out
if sys.argv[1:] not in ([], ["code"]): sys.exit("usage: python3 iface.py [code]")
with tempfile.TemporaryDirectory() as tmp:
    if sys.argv[1:]:
        out("clang", "-target", "arm64-apple-macos13", "-O2", "-x", "c", "-c", "iface.h", "-o", tmp + "/code.o")
        cycles, at = {"ldp": 4, "ldr": 4}, 0          # a load from the nearest cache, everything else 1
        for line in out("objdump", "-d", "--no-show-raw-insn", tmp + "/code.o").splitlines():
            found = re.match(r"\s*([0-9a-f]+):\s+(\w+)\s*([^<;]*)", line)
            if found:
                print(f"{at * 0.41:4.1f} ns  {int(found[1], 16):3}  {found[2]:5}{found[3].strip()}")
                at += cycles.get(found[2], 1)
        print(f"{at * 0.41:4.1f} ns  put begins, after {at} cycles")
    else:
        out("clang", "-O1", "iface.c", "-o", tmp + "/iface")
        print(out(tmp + "/iface"), end="")
