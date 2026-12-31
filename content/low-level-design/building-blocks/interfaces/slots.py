# Compiles slots.cpp twice, the store with version 1 of the interface and the caller with version 2, and runs them together.
import tempfile
from compiler import out
with tempfile.TemporaryDirectory() as tmp:
    for flag, name in ("-DSTORE", "store.o"), ("-DVERSION=2", "caller.o"):
        out("clang++", "-std=c++20", "-c", flag, "slots.cpp", "-o", f"{tmp}/{name}")
    out("clang++", tmp + "/store.o", tmp + "/caller.o", "-o", tmp + "/slots")
    print(out(tmp + "/slots"), end="")
