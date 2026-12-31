"""Machine code of the loop on three processors. Run: python3 asm.py, or python3 asm.py all"""
import os, re, subprocess, sys, tempfile
SOURCE = """#include <stdatomic.h>
void write_up(_Atomic long *board, long mine) {
    long seen = atomic_load_explicit(board, memory_order_relaxed);
    while (mine > seen)
        if (atomic_compare_exchange_weak(board, &seen, mine)) return;
}
"""
KINDS = (("arm64, Apple M1 (Armv8.1 and later)", ["-target", "arm64-apple-macos14", "-mcpu=apple-m1"]),
         ("x86-64, compiled only", ["-target", "x86_64-apple-macos14"]),
         ("arm64 before Armv8.1", ["-target", "aarch64-linux-gnu", "-march=armv8-a", "-mno-outline-atomics"]))
with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "w.c"); open(path, "w").write(SOURCE)
    for name, target in KINDS:
        r = subprocess.run(["clang", *target, "-O2", "-ffreestanding", "-fomit-frame-pointer", "-S", "-o", "-", path], capture_output=True, text=True)
        if r.returncode: sys.exit(r.stderr)
        print(name); lines = []
        for line in r.stdout.splitlines():
            line = re.sub(r"\s*(;|//|## |# ).*", "", line).rstrip()
            if re.match(r"\.?L\w*BB\w+:", line): lines.append("  " + line.lstrip("."))
            elif re.match(r"\s+[a-z]", line): lines.append("      " + line.strip().replace("\t", " ").replace(".LBB", "LBB"))
        if "before" in name and sys.argv[1:] != ["all"]:             # the look, and the pair with the test between its halves
            a, b = (next(i for i, l in enumerate(lines) if word in l) for word in ("ldaxr", "stlxr"))
            lines = [lines[0], "      ...", *lines[a:b + 1], "      ..."]
        print("\n".join(lines))
