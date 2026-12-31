# Deepest recursion against the size of the stack, in C, Java and Python. python3 depth.py (about 30 s, needs cc and java)
import json, os, subprocess, sys, tempfile, threading

SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
if os.path.isdir(SDK): os.environ["SDKROOT"] = SDK        # on this Mac the newest SDK breaks cc
here = os.path.dirname(os.path.abspath(__file__))
JAVA = next((p for p in ("/opt/homebrew/opt/openjdk@26/bin/java",) if os.path.exists(p)), "java")
SIZES = [512, 1024, 2048, 4096, 8192]                    # KiB
run = lambda *command: [int(x) for x in subprocess.run(command, capture_output=True, text=True, check=True).stdout.split()]

def down(n): return 0 if n == 0 else 1 + down(n - 1)

def deepest(works, high):
    low = 1
    while high - low > 1:
        middle = (low + high) // 2
        try: works(middle); low = middle
        except RecursionError: high = middle
    return low

def in_thread(works, size, high):
    answer = []
    threading.stack_size(size * 1024)
    t = threading.Thread(target=lambda: answer.append(deepest(works, high)))
    t.start(); t.join()
    return answer[0]

rows = {}
with tempfile.TemporaryDirectory() as folder:
    for level in ("-O2", "-O0"):
        subprocess.run(["cc", level, os.path.join(here, "depth.c"), "-o", folder + "/deep"], check=True)
        rows["C " + level] = run(folder + "/deep", *map(str, SIZES))
        if level == "-O2": main = run(folder + "/deep", "0")[0]
rows["Java, interpreted"] = run(JAVA, "-Xint", os.path.join(here, "Depth.java"), *map(str, SIZES))
rows["Java, compiled"] = run(JAVA, os.path.join(here, "Depth.java"), *map(str, SIZES))
rows["Python json.loads"] = [in_thread(lambda n: json.loads("[" * n + "]" * n), s, 10**6) for s in SIZES]
rows["Python function"] = [in_thread(down, s, 10**4) for s in SIZES]
print(f"{'stack of the thread':20}", *(f"{s:>8} KiB" for s in SIZES), "  bytes per level")
for name, depth in rows.items():
    slope = (SIZES[-1] - SIZES[0]) * 1024 / (depth[-1] - depth[0]) if depth[-1] != depth[0] else 0
    print(f"{name:20}", *(f"{d:12,}" for d in depth), f"{slope:10.0f}" if slope else "         -")
print(f"C -O2, main thread with 8,176 KiB: {main:,} of {8176 * 1024 // 32:,} predicted")
