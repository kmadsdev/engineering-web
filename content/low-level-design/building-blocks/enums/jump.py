# What clang makes of a switch. Run: python3 jump.py code (the machine code) or python3 jump.py time (a measurement)
import os, pathlib, re, subprocess, sys, tempfile
here = pathlib.Path(__file__).resolve().parent                      # status.cpp and jump.c
env = dict(os.environ)
if sys.platform == "darwin": env["SDKROOT"] = subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip()
def run(*a, **k):
    r = subprocess.run([*map(str, a)], capture_output=True, text=True, env=env, timeout=90, **k)
    assert r.returncode == 0, r.stderr
    return r.stdout
def body(asm, name):                                                # the instructions of one function, without addresses
    part = re.search(r"<_%s>:\n(.*?)(?:\n\n|\Z)" % name, asm, re.S)[1]
    return [re.sub(r"\s+", " ", re.sub(r"0x\w+ <.*", "...", l.split(":", 1)[1]).split(";")[0]).strip() for l in part.splitlines()]
def table_from(arch, jump):                                         # the smallest switch that clang turns into a jump table
    for n in range(2, 40):
        src = "".join(f"void f{i}(void);" for i in range(n)) + "void act(int s){switch(s){" + "".join(f"case {i}:return f{i}();" for i in range(n)) + "}}"
        if re.search(jump, run("clang", "-arch", arch, "-O2", "-S", "-x", "c", "-o", "-", "-", input=src)): return n
what = sys.argv[1] if len(sys.argv) > 1 else ""
with tempfile.TemporaryDirectory() as d:
    if what == "code":
        run("clang++", "-std=c++20", "-arch", "arm64", "-O2", "-Wall", "-Wextra", "-c", "-o", d + "/s.o", here / "status.cpp")
        asm = run("objdump", "-d", "--no-show-raw-insn", d + "/s.o").replace("<ltmp0>:", "<_fee>:")
        for name in ("fee", "fee_all"):
            code = body(asm, name)
            print(f"{name:8}", " ".join(l.split()[0] for l in code[:-2]), "| for any other number:", "; ".join(code[-2:]))
        act, ifs = body(asm, "act"), body(asm, "act_if")
        print("act and act_if are the same, instruction by instruction:", act == ifs)
        print("compares in act:", sum(l.startswith(("cmp", "cbz")) for l in act), " jumps through a table:", sum(l.startswith("br ") for l in act))
        print("jump table from", table_from("arm64", r"\tbr\tx"), "cases on arm64, from", table_from("x86_64", r"jmpq\t\*"), "on x86-64")
    elif what == "time":
        run("clang", "-O2", "-DTREE", "-fno-jump-tables", "-c", "-o", d + "/tree.o", here / "jump.c")
        run("clang", "-O2", "-mllvm", "-aarch64-min-jump-table-entries=4", "-o", d + "/jump", here / "jump.c", d + "/tree.o")
        print(run(d + "/jump", 60), end="")
    else: sys.exit("say code or time")
