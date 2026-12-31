# Starts OrderBytes.java: python3 weigh.py
import os, shutil, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
for path in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")):
    if path and os.path.exists(path) and subprocess.run([path, "-version"], capture_output=True).returncode == 0:
        sys.exit(subprocess.run([path, "-Xint", "-XX:-UseTLAB", os.path.join(here, "OrderBytes.java")], timeout=60).returncode)
sys.exit("this program needs Java 17 or newer")
