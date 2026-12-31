"""Builds a C or Java program of this page and runs it. Run: python3 native.py guess.c"""
import os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) != 2 or sys.argv[1] not in ("guess.c", "Contract.java"):
    sys.exit("python3 native.py guess.c   or   python3 native.py Contract.java")
source = os.path.join(HERE, sys.argv[1])
if source.endswith(".java"):
    java = next((p for p in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")) if p and os.path.exists(p)), None)
    sys.exit(subprocess.run([java, source]).returncode if java else "no Java found")
env = dict(os.environ)
if os.path.exists("/usr/bin/xcrun"):
    env["SDKROOT"] = subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip()
with tempfile.TemporaryDirectory() as box:
    subprocess.run(["cc", "-O2", source, "-o", os.path.join(box, "p")], env=env, check=True)
    sys.exit(subprocess.run([os.path.join(box, "p")], timeout=50).returncode)
