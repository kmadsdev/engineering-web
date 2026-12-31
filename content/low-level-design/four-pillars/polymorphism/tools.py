# Compiles C and C++ into a temporary folder. Shared by layout.py, machine.py, slice.py and speed.py.
import os, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
if os.path.exists(SDK): os.environ["SDKROOT"] = SDK    # the newest SDK on this Mac doesn't fit its linker

def out(*command, ok=True):
    r = subprocess.run(command, cwd=HERE, capture_output=True, text=True, timeout=100)
    if ok and r.returncode: raise SystemExit(r.stderr[:2000])
    return r.stdout if ok else r.stdout + r.stderr

def run(source, *args, flags=()):
    with tempfile.TemporaryDirectory() as folder:
        out("clang++" if source.endswith("cpp") else "clang", "-O2", *flags, source, "-o", folder + "/program")
        return out(folder + "/program", *args)
