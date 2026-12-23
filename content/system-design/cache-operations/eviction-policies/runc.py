# Builds a C program of this folder and runs it: python3 runc.py policies.c hits
import os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ)
if sys.platform == "darwin":                         # a Mac can have several SDKs, take the one that belongs to the compiler
    env["SDKROOT"] = subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip()
with tempfile.TemporaryDirectory() as folder:
    exe = os.path.join(folder, "program")
    subprocess.run(["cc", "-O2", "-o", exe, os.path.join(here, sys.argv[1]), "-lm", "-lpthread"], check=True, env=env)
    sys.exit(subprocess.run([exe] + sys.argv[2:]).returncode)
