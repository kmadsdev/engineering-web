# Compiles traps.c and starts it: python3 traps.py
import os, subprocess, tempfile
SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
def compiled(source, *options):
    exe = os.path.join(tempfile.mkdtemp(), "a.out")
    sdk = ["-isysroot", SDK] if os.path.isdir(SDK) else []
    subprocess.run(["cc", *options, *sdk, "-o", exe, os.path.join(os.path.dirname(os.path.abspath(__file__)), source)], check=True)
    return exe
if __name__ == "__main__":
    print(subprocess.run([compiled("traps.c", "-O2")], check=True, capture_output=True, text=True).stdout, end="")
