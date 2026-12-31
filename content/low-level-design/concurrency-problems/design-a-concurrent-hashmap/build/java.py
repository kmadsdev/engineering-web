"""Starts a Java program of this folder: python3 java.py StripedMap
StripedMap.java, HookMap.java, SignMap.java, History.java, Look.java, Recursive.java, RemoveMap.java, Once.java and Idle.java need Java 22 or newer."""
import os, re, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def find_java():
    for java in ("/opt/homebrew/opt/openjdk/bin/java", shutil.which("java")):
        if java and os.path.exists(java):
            text = subprocess.run([java, "-version"], capture_output=True, text=True).stderr
            version = re.search(r'version "(\d+)', text)
            if version and int(version.group(1)) >= 22:
                return java
    sys.exit("These programs need Java 22 or newer: https://jdk.java.net")

def run(name, *args, options=()):
    source = os.path.join(HERE, name + ".java")
    if not re.fullmatch(r"\w+", name) or not os.path.exists(source):
        sys.exit("There's no program called %s.java here." % name)
    return subprocess.run([find_java(), *options, source, *args], timeout=100).returncode

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Say which program: python3 java.py StripedMap")
    look = ("--add-opens", "java.base/java.util.concurrent=ALL-UNNAMED") if sys.argv[1] == "Look" else ()
    sys.exit(run(sys.argv[1], *sys.argv[2:], options=look))
