"""Compiles and runs merge.c in a folder of its own. Run: python3 merge.py"""
import glob, os, subprocess, tempfile
with tempfile.TemporaryDirectory() as d:
    here = os.path.dirname(os.path.abspath(__file__))
    older = sorted(glob.glob("/Library/Developer/CommandLineTools/SDKs/MacOSX*.*.sdk"), reverse=True)     # Mac: a compiler can be older than its newest SDK
    for sdk in [None, *older]:
        env = dict(os.environ, SDKROOT=sdk) if sdk else None
        if subprocess.run(["cc", "-O2", here + "/merge.c", "-o", d + "/merge"], env=env, capture_output=True).returncode == 0: break
    print(subprocess.run([d + "/merge"], capture_output=True, text=True, check=True).stdout, end="")
