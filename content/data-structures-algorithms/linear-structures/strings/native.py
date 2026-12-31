# Compiles and starts one program in C, C++, Java or JavaScript. Run: python3 native.py object.cpp
import os, shutil, subprocess, sys, tempfile

if len(sys.argv) != 2 or not os.path.exists(sys.argv[1]):
    sys.exit("Which file? For example: python3 native.py object.cpp")
name = sys.argv[1]
sdk = ["xcrun", "--sdk", "macosx"] if shutil.which("xcrun") else []
if name.endswith(".js"):
    node = next((n for n in (shutil.which("node"), "/opt/homebrew/bin/node") if n and os.path.exists(n)), None)
    if not node:
        sys.exit("Node isn't installed here.")
    run = subprocess.run([node, name], capture_output=True, text=True)
    print(run.stdout, end="")
elif name.endswith(".java"):
    java = next((j for j in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")) if j and os.path.exists(j)), None)
    if not java:
        sys.exit("Java isn't installed here.")
    flags = ["--sun-misc-unsafe-memory-access=allow"] if "Unsafe" in open(name).read() else []
    run = subprocess.run([java] + flags + [name], capture_output=True, text=True)
    print(run.stdout, end="")
else:
    with tempfile.TemporaryDirectory() as folder:
        program = os.path.join(folder, "program")
        compiler = ["c++", "-std=c++17"] if name.endswith(".cpp") else ["cc"]
        subprocess.run(sdk + compiler + ["-O1", "-o", program, name], check=True)
        run = subprocess.run([program], capture_output=True, text=True)
        print(run.stdout, end="")
sys.exit(run.returncode)
