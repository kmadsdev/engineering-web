# Finds a Java that's new enough, compiles one file into a folder of its own and runs it.
import atexit
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def find():
    for java in ("/opt/homebrew/opt/openjdk/bin/java", shutil.which("java")):
        if java and os.path.exists(java):
            words = subprocess.run([java, "-version"], capture_output=True, text=True).stderr.split('"')
            if len(words) > 1 and words[1].split(".")[0].isdigit() and int(words[1].split(".")[0]) >= 25:
                return java
    sys.exit("This program needs Java 25 or newer.")


def compile_(name, *more):
    out = tempfile.TemporaryDirectory()
    atexit.register(out.cleanup)
    done = subprocess.run([find() + "c", "-d", out.name, *more, os.path.join(HERE, name + ".java")], capture_output=True, text=True)
    if done.returncode:
        sys.exit(done.stderr)
    return out.name
