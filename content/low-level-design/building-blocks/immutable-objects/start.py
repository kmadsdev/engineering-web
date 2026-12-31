# Starts a Java or C program that lies next to it. Run: python3 start.py TornDate.java
import os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
KNOWN = {"TornDate.java", "Dates.java", "Who.java", "Doors.java", "Garbage.java", "literal.c"}

def java():                                         # the newest one that can be found, 26 or later
    for path in ("/opt/homebrew/opt/openjdk/bin/java", shutil.which("java")):
        if path and os.path.exists(path):
            said = subprocess.run([path, "-version"], capture_output=True, text=True, timeout=30).stderr
            version = re.search(r'version "(\d+)', said)
            if version and int(version[1]) >= 26: return path
    sys.exit("This program needs Java 26 or later, and there is none on this computer.")

def compiler():                                     # on a Mac xcrun picks headers that fit the linker
    if sys.platform == "darwin" and shutil.which("xcrun"): return ["xcrun", "--sdk", "macosx", "cc"]
    return [shutil.which("cc") or sys.exit("This program needs a C compiler named cc, and there is none on this computer.")]

def start(name, *words, options=()):
    if name not in KNOWN:
        sys.exit("say one of: " + ", ".join(sorted(KNOWN)))
    path = os.path.join(HERE, name)
    if name.endswith(".java"):
        return subprocess.run([java(), *options, path, *words], capture_output=True, text=True, timeout=120)
    with tempfile.TemporaryDirectory() as folder:
        program = os.path.join(folder, "program")
        done = subprocess.run([*compiler(), "-O2", "-w", "-o", program, path], capture_output=True, text=True)
        if done.returncode: sys.exit("The C compiler refused " + name + ":\n" + done.stderr)
        return subprocess.run([program, *words], capture_output=True, text=True, timeout=20)

if __name__ == "__main__":
    done = start(*(sys.argv[1:] or [""]))
    print((done.stdout + done.stderr).rstrip())
