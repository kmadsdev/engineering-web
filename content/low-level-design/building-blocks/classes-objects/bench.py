# Time of the layouts in C++, of one withdraw in C++ and Python, and memory of ten million accounts in Java.
# .research/lab python3 bench.py
import os, subprocess, tempfile, timeit
JAVA = os.environ.get("JAVA26", "/opt/homebrew/opt/openjdk@26/bin") + "/"
os.sys.path.insert(0, "build")
SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
if os.path.exists(SDK):                # the newest SDK on this Mac doesn't fit its linker
    os.environ.setdefault("SDKROOT", SDK)

def out(*command):
    return subprocess.run(command, check=True, capture_output=True, text=True).stdout

with tempfile.TemporaryDirectory() as tmp:
    out("clang++", "-std=c++20", "-O2", "bench.cpp", "-o", tmp + "/bench")
    print(out(tmp + "/bench"), end="", flush=True)
    from step2 import Account
    ana = Account(1001, 1 << 60)
    t = sorted(timeit.repeat(lambda: ana.withdraw(1), number=500_000, repeat=5))[2]
    empty = sorted(timeit.repeat(lambda: None, number=500_000, repeat=5))[2]
    print(f"  Python, one account {(t - empty) / 500_000 * 1e9:5.0f} ns")
    out(JAVA + "javac", "-XDignore.symbol.file", "-nowarn", "-d", tmp, "Accounts.java")
    for flag in "-XX:-UseCompactObjectHeaders", "-XX:+UseCompactObjectHeaders":
        print("Java 26,", flag)
        print(out(JAVA + "java", flag, "-XX:+UseSerialGC", "-Xms2g", "-Xmx2g", "--sun-misc-unsafe-memory-access=allow", "-cp", tmp, "Accounts"), end="")
