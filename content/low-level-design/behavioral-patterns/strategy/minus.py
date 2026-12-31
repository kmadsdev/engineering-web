# The rule "return a - b" with two numbers near two billion, in C and in Java. Run: python3 minus.py
import os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
CC = ["xcrun", "--sdk", "macosx", "cc"] if sys.platform == "darwin" else ["cc"]
JAVA = "/opt/homebrew/opt/openjdk/bin/java"
java = JAVA if os.path.exists(JAVA) else shutil.which("java")
if not java:
    raise SystemExit("this program needs Java 11 or later")
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "minus")
    subprocess.run([*CC, "-O2", "-fwrapv", "-o", program, os.path.join(HERE, "minus.c")], check=True)
    print(subprocess.run([program], check=True, capture_output=True, text=True).stdout, end="")
print(subprocess.run([java, os.path.join(HERE, "Minus.java")], check=True, capture_output=True, text=True).stdout, end="")
