# What the one line `balance -= 80` is for the processor. Run: python3 asm.py      Needs Apple's cc, and doesn't run the code.
import re, subprocess, tempfile
CODE = """#include <stdatomic.h>
void plain(long *balance)          { *balance -= 80; }
void atomic(_Atomic long *balance) { *balance -= 80; }
"""
with tempfile.TemporaryDirectory() as home:
    open(home + "/a.c", "w").write(CODE)
    print(subprocess.run(["cc", "--version"], capture_output=True, text=True).stdout.splitlines()[0])
    for arch, wanted in (("arm64", "ldr|sub|str|ldadd|mov"), ("x86_64", "sub|add|lock")):
        subprocess.run(["cc", "-arch", arch, "-O1", "-c", "-o", home + "/a.o", home + "/a.c"], check=True)
        text = subprocess.run(["objdump", "-d", "--no-leading-addr", home + "/a.o"], capture_output=True, text=True, check=True).stdout
        name, before = "plain", ""
        for line in text.splitlines():
            head = re.match(r"\S*<_(\w+)>:", line)
            if head: name = head[1]
            part = re.match(r"\s*((?:[0-9a-f]{2,8} )+)\s*(.+)", line)
            if not part or not re.match(wanted, part[2]): continue
            code = part[1].strip()
            if arch == "arm64": code = " ".join(code[i:i + 2] for i in (6, 4, 2, 0))      # memory holds the lowest byte first
            words = " ".join(part[2].split(";")[0].split())
            if words == "lock": before = code + " "; continue            # objdump prints the prefix on a line of its own
            print(f"{arch:8}{name:8}{before + code:18}{'lock ' if before else ''}{words}"); before = ""
