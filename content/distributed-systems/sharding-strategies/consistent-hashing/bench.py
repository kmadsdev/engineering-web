# Compiles lookup.c into a folder of its own and runs it. python3 bench.py
import glob
import os
import pathlib
import subprocess
import tempfile

source = str(pathlib.Path(__file__).resolve().parent / "lookup.c")
# On a Mac the compiler can be older than its newest SDK, so older ones are tried too.
sdks = [None] + sorted(glob.glob("/Library/Developer/CommandLineTools/SDKs/MacOSX*.*.sdk"), reverse=True)
with tempfile.TemporaryDirectory() as folder:
    for sdk in sdks:
        env = dict(os.environ, SDKROOT=sdk) if sdk else None
        if subprocess.run(["cc", "-O2", "-o", f"{folder}/lookup", source], env=env, capture_output=True).returncode == 0:
            break
    else:
        raise SystemExit("cc could not compile lookup.c")
    print(subprocess.run([f"{folder}/lookup"], check=True, capture_output=True, text=True).stdout, end="")
