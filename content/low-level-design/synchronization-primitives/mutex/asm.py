"""Machine code of a look, a take and a give-back on two processors. Run: python3 asm.py"""
import os, re, subprocess, sys, tempfile
SOURCE = """#include <stdatomic.h>
#include <stdint.h>
void sign(_Atomic uint32_t *w) { if (atomic_load_explicit(w, memory_order_relaxed) == 0) atomic_store_explicit(w, 1, memory_order_relaxed); }
uint32_t take(_Atomic uint32_t *w) { return atomic_exchange_explicit(w, 2, memory_order_acquire); }
uint32_t give(_Atomic uint32_t *w) { return atomic_exchange_explicit(w, 0, memory_order_release); }
"""
with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "w.c"); open(path, "w").write(SOURCE)
    for name, target in (("ARM64, Apple M1", ["-target", "arm64-apple-macos14", "-mcpu=apple-m1"]), ("x86-64", ["-target", "x86_64-apple-macos14"])):
        r = subprocess.run(["clang", *target, "-O2", "-ffreestanding", "-fomit-frame-pointer", "-S", "-o", "-", path], capture_output=True, text=True)
        if r.returncode: sys.exit(r.stderr)
        print(name)
        for line in r.stdout.splitlines():
            line = re.sub(r"\s*(;|## ).*", "", line).rstrip()
            if re.match(r"_\w+:", line): print("  " + line[1:])
            elif re.match(r"L\w*BB\w+:", line): print("  " + line)
            elif re.match(r"\s+[a-z]", line) and not line.strip().startswith("."): print("      " + line.strip().replace("\t", " "))
