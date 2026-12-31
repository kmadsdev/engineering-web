# One formula, three languages: which names get the same hash, and which server? Run: python3 agree.py
import os, shutil, subprocess, sys
from hashes import fnv1a
here = os.path.dirname(os.path.abspath(__file__))
find = lambda name, *places: shutil.which(name) or next(p for p in places if os.path.exists(p))
NODE, JAVA = find("node", "/opt/homebrew/bin/node"), next(p for p in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")) if p and os.path.exists(p))
names = ["Anna", "Pippa", "Zoë", "Jürgen", "Łukasz"]
def run(*command): return subprocess.run(command, capture_output=True, text=True, check=True, timeout=60, env={"LC_ALL": "en_US.UTF-8"}).stdout.splitlines()
def main():
    python = [f"{fnv1a(n.encode('utf-8')):016x}" for n in names]
    java_lines = [line.split() for line in run(JAVA, "-Dsun.jnu.encoding=UTF-8", os.path.join(here, "Agree.java"), *names)]
    java = [line[0] for line in java_lines]
    node = run(NODE, os.path.join(here, "agree.js"), *names)
    print("name     Python           %16 %12  Java             %16 %12  JavaScript       %16 %12")
    for name, *three in zip(names, python, java, node):
        print(f"{name:7}", "  ".join(f"{h}  {int(h, 16) % 16:2}  {int(h, 16) % 12:2}" for h in three), "" if len(set(three)) == 1 else " <- differ")
        assert [int(java[names.index(name)], 16) % n for n in (16, 12)] == [int(v) for v in java_lines[names.index(name)][1:3]]
    print("Java's own h % 16 and h % 12 for Pippa:", *java_lines[1][3:])
main()
