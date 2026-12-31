# What clang makes of each word, for three processors. Run: python3 asm.py      Needs clang, runs none of the code
import os, re, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
cc = ["xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else ["clang"]
TARGETS = {"ARMv8.0": "-target aarch64-linux-gnu -march=armv8-a -mno-outline-atomics", "ARMv8.3": "-target aarch64-linux-gnu -march=armv8.3-a",
           "x86-64": "-target x86_64-linux-gnu"}
def code(flags):
    with tempfile.TemporaryDirectory() as home:
        subprocess.run(cc + flags.split() + ["-O2", "-fomit-frame-pointer", "-fno-asynchronous-unwind-tables", "-S", "-o", home + "/w.s", here + "/words.c"], check=True)
        text = open(home + "/w.s").read()
    found, name = {}, ""
    for line in text.splitlines():
        line = re.split(r"//|#\s|;", line)[0].strip().replace("\t", " ")
        head = re.fullmatch(r"_?(\w+):", line)
        if head: name = head[1]; found[name] = []
        elif line and line[0] not in ".#" and not line.startswith(("ret", "mov w", "movl $1")): found[name].append(re.sub(r"\.LBB\w+", "again", line))
    return found
if __name__ == "__main__":
    print(subprocess.run(cc + ["--version"], capture_output=True, text=True).stdout.splitlines()[0])
    for name, flags in TARGETS.items(): print(f"{name}: {flags}")
    made = [code(flags) for flags in TARGETS.values()]
    print(f"\n{'':16}" + "".join(f"{n:28}" for n in TARGETS).rstrip())
    for word in made[0]:
        rows = [m[word] or ["(nothing)"] for m in made]
        for i in range(max(map(len, rows))):
            print(f"{word if not i else '':16}" + "".join(f"{(r[i] if i < len(r) else ''):28}" for r in rows).rstrip())
