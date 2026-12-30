# Compiles contention.c into a scratch folder and runs it. Run: python3 bench.py, or bench.py spread   (needs a C compiler and macOS)
import glob, os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
with tempfile.TemporaryDirectory() as scratch:
    program = os.path.join(scratch, "contention")
    for sdk in [None, *sorted(glob.glob("/Library/Developer/CommandLineTools/SDKs/MacOSX*.sdk"))]:   # the usual one first
        env = dict(os.environ, SDKROOT=sdk) if sdk else None
        built = subprocess.run(["cc", "-O2", "-o", program, os.path.join(here, "contention.c")], env=env, capture_output=True, text=True)
        if built.returncode == 0: break
    else:
        sys.exit(built.stderr)
    print(subprocess.run([program, *sys.argv[1:]], capture_output=True, text=True, check=True, timeout=40).stdout, end="")
