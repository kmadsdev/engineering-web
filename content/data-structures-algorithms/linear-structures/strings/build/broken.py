# Compiles rail.c and lets it print past the end of a line. Run: python3 broken.py
import os, re, shutil, subprocess, tempfile

cc = (["xcrun", "--sdk", "macosx"] if shutil.which("xcrun") else []) + ["cc"]
source = os.path.join(os.path.dirname(os.path.abspath(__file__)), "rail.c")
with tempfile.TemporaryDirectory() as folder:
    program = os.path.join(folder, "rail")
    subprocess.run(cc + ["-O0", "-w", "-o", program, source], check=True)
    print("two lines side by side:", subprocess.run([program], capture_output=True).stdout.decode())
    subprocess.run(cc + ["-O0", "-w", "-g", "-fsanitize=address", "-o", program, source], check=True)
    run = subprocess.run([program, "alone"], capture_output=True, env=dict(os.environ, ASAN_OPTIONS="abort_on_error=0"))
    text = run.stderr.decode(errors="replace")
    print("with -fsanitize=address, exit code %d:" % run.returncode)
    for pattern in (r"ERROR: (AddressSanitizer: [\w-]+)", r"(READ of size \d+)", r"(is located .* region)"):
        print("  " + re.search(pattern, text).group(1))
