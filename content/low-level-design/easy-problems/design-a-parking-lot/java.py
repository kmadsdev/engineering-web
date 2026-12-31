"""Starts the Java programs of this page.   Run: python3 java.py test     (or: speed)"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

FILES = {"test": "GarageTest.java", "speed": "LockBench.java"}          # GarageTest.java compiles Garage.java along


def find_java():                                           # the first Java that's new enough, or None
    for name in ("java", "/opt/homebrew/opt/openjdk/bin/java", "/usr/local/opt/openjdk/bin/java"):
        if shutil.which(name):
            text = subprocess.run([name, "-version"], stderr=subprocess.PIPE, text=True, timeout=20).stderr
            found = re.search(r'version "(\d+)', text)
            if found and int(found.group(1)) >= 22:
                return name
    return None


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in FILES:
        sys.exit("Say which one: python3 java.py " + " | ".join(FILES))
    if not find_java():
        sys.exit("No Java 22 or newer found (the page used Java 26).")
    sys.exit(subprocess.run([find_java(), "-Duser.timezone=UTC", FILES[sys.argv[1]]], cwd=Path(__file__).resolve().parent, timeout=60).returncode)
