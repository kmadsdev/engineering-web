# Starts one of this page's Java programs. Run: python3 jrun.py Order.java     (needs Java 21 or newer)
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BREW = "/opt/homebrew/opt/openjdk/bin/java"


def java(name="java"):
    path = BREW if os.path.exists(BREW) else shutil.which("java")
    if not path:
        sys.exit("this program needs Java 21 or newer, and there's none here")
    found = re.search(r'version "(\d+)', subprocess.run([path, "-version"], capture_output=True, text=True).stderr)
    if not found or int(found.group(1)) < 21:
        sys.exit("this program needs Java 21 or newer, and yours is older")
    return os.path.join(os.path.dirname(os.path.realpath(path)), name)


def run(words, seconds=60):
    if words[0] == "Ctl.java":                                  # the only one that looks into a private field
        words = ["--add-opens", "java.base/java.util.concurrent=ALL-UNNAMED", *words]
    return subprocess.run([java(), *words], capture_output=True, text=True, timeout=seconds, cwd=HERE)


if __name__ == "__main__":
    known = sorted(f for f in os.listdir(HERE) if f.endswith(".java"))
    if len(sys.argv) < 2 or sys.argv[1] not in known:
        sys.exit("usage: python3 jrun.py FILE [words], FILE is one of: " + ", ".join(known))
    done = run(sys.argv[1:])
    print(done.stdout + done.stderr, end="")
    sys.exit(done.returncode)
