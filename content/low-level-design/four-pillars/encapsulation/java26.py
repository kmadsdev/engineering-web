# Finds a Java of version 26 or later, compiles one file into a temporary folder and runs it there.
import os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
NEW = "/opt/homebrew/opt/openjdk@26/bin"

def tool(name):
    return os.path.join(NEW, name) if os.path.exists(os.path.join(NEW, name)) else shutil.which(name)

def start(source, runs):
    """runs = [(switches, arguments)]. Returns the output of each run, error lines included."""
    if not tool("javac"): sys.exit("This program needs Java 26: https://jdk.java.net")
    with tempfile.TemporaryDirectory() as folder:
        made = subprocess.run([tool("javac"), "-d", folder, os.path.join(HERE, source + ".java")],
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
        if made.returncode: sys.exit(made.stdout)               # its warnings about Unsafe are left out
        texts = []
        for switches, args in runs:
            p = subprocess.run([tool("java"), *switches, "-cp", folder, source, *args], stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, universal_newlines=True, timeout=60)
            text = re.sub(r"file:\S*?/(?=\)|\s|$)", "file:FOLDER/", p.stdout)      # differs from run to run
            texts.append(re.sub(r"@[0-9a-f]{5,8}\b", "@NUMBER", text))
        return texts
