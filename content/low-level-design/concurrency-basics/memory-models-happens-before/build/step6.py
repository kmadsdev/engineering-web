# Starts Box.java with a plain flag and with a volatile one. Run: python3 step6.py      Needs Java 17 or newer
import os, shutil, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
java = next((p for p in ("/opt/homebrew/opt/openjdk/bin/java", shutil.which("java")) if p and os.path.exists(p)), None)
version = java and subprocess.run([java, "-version"], capture_output=True, text=True).stderr.split('"')
if not java or len(version) < 2 or int(version[1].split(".")[0]) < 17: sys.exit("this needs Java 17 or newer")
print("Java", version[1].split(".")[0])
with tempfile.TemporaryDirectory() as home:
    subprocess.run([java + "c", "-d", home, here + "/Box.java"], check=True)
    for flag in ("plain", "volatile"):
        runs = [int(subprocess.run([java, "-cp", home, "Box", flag], capture_output=True, timeout=30, check=True).stdout) for _ in range(5)]
        print(f"{flag + ' flag':14} flag up, slip too old: {min(runs):9,} to {max(runs):9,} of 2,000,000 looks, 5 runs")
