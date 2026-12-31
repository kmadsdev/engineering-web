# Starts a program in another language. Run: python3 start.py Threads.java | Bytes.java | bytes.cpp | entry.c | build/Lru.java
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = ("Threads.java", "Bytes.java", "bytes.cpp", "entry.c", "build/Lru.java")


def java():
    for path in ("/opt/homebrew/opt/openjdk/bin/java", shutil.which("java")):
        if path and os.path.exists(path):
            text = subprocess.run([path, "-version"], capture_output=True, text=True).stderr
            found = re.search(r'version "(\d+)', text)
            if found and int(found.group(1)) >= 21:
                return path
    sys.exit("This program needs Java 21 or later.")


def main(name):
    path = os.path.join(HERE, name)
    if name.endswith(".java"):
        return subprocess.run([java(), path]).returncode
    compiler = {"c": ["cc"], "cpp": ["c++", "-std=c++17"]}[name.rsplit(".", 1)[1]]
    if sys.platform == "darwin":
        compiler = ["xcrun", "--sdk", "macosx"] + compiler
    elif not shutil.which(compiler[0]):
        sys.exit("This program needs a compiler for C and C++.")
    with tempfile.TemporaryDirectory() as folder:
        program = os.path.join(folder, "program")
        subprocess.run(compiler + ["-O2", "-Wall", "-o", program, path], check=True)
        return subprocess.run([program]).returncode


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in FILES:
        sys.exit("say which program: " + ", ".join(FILES))
    sys.exit(main(sys.argv[1]))
