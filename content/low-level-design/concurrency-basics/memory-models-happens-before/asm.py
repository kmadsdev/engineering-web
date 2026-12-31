# What the compiler makes of the functions in lines.c. Run: python3 asm.py moved | words      Needs clang
import os, re, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
SHOW = {"moved": ("corrected", "wait_first", "wait_count", "same_twice"), "words": ("put_relaxed", "put_release", "wait_relaxed", "wait_acquire")}
if sys.argv[1:] not in (["moved"], ["words"]): sys.exit("say moved or words")
cc = ["xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else ["clang"]

def code(target, file):
    subprocess.run(cc + ["-target", target, "-O2", "-fomit-frame-pointer", "-c", "-o", file, here + "/lines.c"], check=True)
    text = subprocess.run(["objdump", "-d", file], capture_output=True, text=True, check=True).stdout
    found, name = {}, ""
    for line in text.splitlines():
        head = re.match(r"([0-9a-f]+) <_?(\w+)>:", line)
        if head: name, start = head[2], int(head[1], 16)
        place, _, rest = line.partition(":")
        if head or not re.fullmatch(r"\s*[0-9a-f]+", place) or "nop" in rest: continue
        rest = re.sub(r"^\s*([0-9a-f]{2,8} )+\s*", "", rest.replace("\t", " \t", 1).lstrip()).strip()
        words = " ".join(re.sub(r"[;#]{1,2} .*", "", rest).split())
        words = re.sub(r"0x([0-9a-f]+) <.*", lambda m: "to line " + format(int(m[1], 16) - start, "x"), words)
        found.setdefault(name, []).append(f"{int(place, 16) - start:2x}  {words}")
    return found

with tempfile.TemporaryDirectory() as home:
    print(subprocess.run(cc + ["--version"], capture_output=True, text=True).stdout.splitlines()[0])
    arm, x86 = code("arm64-apple-macos13", home + "/a.o"), code("x86_64-apple-macos13", home + "/b.o")
    if sys.argv[1] == "moved":
        flag_up, slip_in = (next(i for i, l in enumerate(arm["corrected"]) if l.split()[1] == "str" and at in l) for at in ("[x0, #0x100]", "[x0]"))
        assert flag_up < slip_in and sum(" str" in l for l in arm["corrected"]) == 2      # the first slip is gone
    for name in SHOW[sys.argv[1]]:
        left, right = arm.get(name) or ["(no code)"], x86.get(name) or ["(no code)"]
        print(f"\n{name + ', ARM':34}{name}, x86-64")
        for i in range(max(len(left), len(right))):
            print(f"  {left[i] if i < len(left) else '':32}  {right[i] if i < len(right) else ''}".rstrip())
