# The bytes of a handed-over rule in C, C++ and Python, and what the compiler makes of its call. Run: python3 bytes.py
import os, re, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
CXX = ["xcrun", "--sdk", "macosx", "c++"] if sys.platform == "darwin" else ["c++"]

def discount(percent, start):
    def rule(full, hour):
        return full - full * percent // 100 if hour >= start else full
    return rule

with tempfile.TemporaryDirectory() as folder:
    out = os.path.join(folder, "bytes")
    subprocess.run([*CXX, "-O2", "-std=c++17", "-o", out, os.path.join(HERE, "bytes.cpp")], check=True)
    print(subprocess.run([out], check=True, capture_output=True, text=True).stdout, end="")
    evening = discount(20, 17)
    assert evening(10200, 18) == 8160 and evening(10200, 16) == 10200
    cells = dict(zip(evening.__code__.co_freevars, (c.cell_contents for c in evening.__closure__)))
    print(f"Python: function with {len(cells)} cells       {cells}")
    print()
    for name, flag in (("function pointer", ["-DPOINTER"]), ("lambda", [])):
        subprocess.run([*CXX, "-O2", "-std=c++17", "-c", *flag, "-o", out + ".o", os.path.join(HERE, "calls.cpp")], check=True)
        code = subprocess.run(["objdump", "-d", "--no-show-raw-insn", out + ".o"], check=True, capture_output=True, text=True).stdout
        jumps = len(re.findall(r"\bblr\b|\bcall\w*\s+\*", code))
        print(f"std::sort with a {name:17} {jumps:3} calls through a register in the machine code")
