# Compiles line.c with the C compiler of this computer and runs it. Run: python3 line.py
import os, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
program = os.path.join(tempfile.mkdtemp(), "line")
if sys.platform == "darwin":                            # the libraries that belong to the compiler of Xcode
    os.environ["SDKROOT"] = subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip()
subprocess.run(["cc", "-O2", os.path.join(here, "line.c"), "-o", program], check=True)
print(subprocess.run([program], capture_output=True, text=True, check=True).stdout, end="")
