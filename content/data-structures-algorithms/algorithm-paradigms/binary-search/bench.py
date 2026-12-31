# Compiles bench.c and runs it: python3 bench.py, or python3 bench.py check. Needs a C compiler (written for a Mac).
import os, platform, re, subprocess, sys, tempfile
env = dict(os.environ, SDKROOT=subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip())
with tempfile.TemporaryDirectory() as box:
    subprocess.run(["cc", "-O2", "-o", box + "/bench", "bench.c"], check=True, env=env)
    if sys.argv[1:] != ["check"]:
        chip = subprocess.run(["sysctl", "-n", "machdep.cpu.brand_string"], capture_output=True, text=True).stdout.strip()
        cc = subprocess.run(["cc", "--version"], capture_output=True, text=True).stdout.split("\n")[0]
        print(f"{chip}, macOS {platform.mac_ver()[0]}, {cc}, -O2", flush=True)
        saving = re.search(r"lowpowermode\s+(\d)", subprocess.run(["pmset", "-g"], capture_output=True, text=True).stdout)
        print("energy saving mode", "on" if saving and saving[1] == "1" else "off", flush=True)
    sys.exit(subprocess.run([box + "/bench", *sys.argv[1:]], timeout=140).returncode)
