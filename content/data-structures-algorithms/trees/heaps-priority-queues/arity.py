# Builds arity.cpp and runs it. Run: python3 arity.py   (needs a C++ compiler)
import os, platform, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
env = dict(os.environ)
if os.path.exists("/usr/bin/xcrun"):
    env["SDKROOT"] = subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip()
with tempfile.TemporaryDirectory() as box:
    program = os.path.join(box, "arity")
    subprocess.run(["c++", "-std=c++17", "-O2", os.path.join(HERE, "arity.cpp"), "-o", program], env=env, check=True)
    chip = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True).stdout.strip() or platform.machine()
    print(f"{chip}, -O2, 16-byte entries, ns for one pop and one push, fastest of 21 rounds")
    print(subprocess.run([program], capture_output=True, text=True, timeout=100, check=True).stdout, end="")
