# Builds withdraw.c in a folder of its own and starts it. Run: python3 withdraw.py versions | windows | logs
import os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
if sys.argv[1:] not in (["versions"], ["windows"], ["logs"]): sys.exit("say versions, windows or logs")
with tempfile.TemporaryDirectory() as home:
    subprocess.run(["xcrun", "--sdk", "macosx", "cc", "-O2", "-o", home + "/withdraw", here + "/withdraw.c"], check=True)
    sys.exit(subprocess.run([home + "/withdraw", sys.argv[1]], timeout=60).returncode)
