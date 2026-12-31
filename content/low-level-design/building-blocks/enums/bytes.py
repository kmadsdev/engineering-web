# The same 6 in three places: C++, Java, a Protocol Buffers message. Run: python3 bytes.py
import os, pathlib, shutil, subprocess, sys, tempfile
here = pathlib.Path(__file__).resolve().parent                      # bytes.cpp and build/java/Bytes.java
brew = "/opt/homebrew/opt/openjdk@26/bin"
env = dict(os.environ)
if os.path.isdir(brew): env["PATH"] = brew + os.pathsep + env["PATH"]
if sys.platform == "darwin": env["SDKROOT"] = subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip()
def run(*a):
    r = subprocess.run([shutil.which(a[0], path=env["PATH"]) or a[0], *map(str, a[1:])], capture_output=True, text=True, env=env, timeout=60)
    assert r.returncode == 0, r.stderr
    return r.stdout
def varint(n):                                                      # seven bits per byte, the last byte is below 128
    out = b""
    while n > 127: out, n = out + bytes([n & 127 | 128]), n >> 7
    return out + bytes([n])
with tempfile.TemporaryDirectory() as d:
    run("clang++", "-std=c++20", "-o", d + "/bytes", here / "bytes.cpp")
    print(run(d + "/bytes"), end="")
    run("javac", "-nowarn", "-d", d, here / "build" / "java" / "Bytes.java")
    print(run("java", "-XX:+UseSerialGC", "-Xmx1g", "-cp", d, "Bytes"), end="")
message = varint(1 << 3 | 0) + varint(7001) + varint(2 << 3 | 0) + varint(6)       # field 1 = id, field 2 = status
print("the message, 5 bytes        ", message.hex(" "))
assert message == bytes([0x08, 0xd9, 0x36, 0x10, 0x06])
