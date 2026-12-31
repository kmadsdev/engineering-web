# The bytes of one account in C++ and in Java, and the machine code of withdraw. Needs clang and Java 26.
# python3 layout.py cpp | code | java | escape
import os, subprocess, sys, tempfile
JAVA = os.environ.get("JAVA26", "/opt/homebrew/opt/openjdk@26/bin") + "/"
SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
if os.path.exists(SDK):                # the newest SDK on this Mac doesn't fit its linker
    os.environ.setdefault("SDKROOT", SDK)

def out(*command):
    return subprocess.run(command, check=True, capture_output=True, text=True).stdout

with tempfile.TemporaryDirectory() as tmp:
    if sys.argv[1] == "java":
        out(JAVA + "javac", "-XDignore.symbol.file", "-nowarn", "-d", tmp, "JavaBytes.java")
        for flag, size in ("-XX:-UseCompactObjectHeaders", 40), ("-XX:+UseCompactObjectHeaders", 32):
            print(flag)
            text = out(JAVA + "java", flag, "-XX:+UseSerialGC", "--sun-misc-unsafe-memory-access=allow", "-cp", tmp, "JavaBytes", str(size))
            print(text, end="")
            header = int.from_bytes(bytes.fromhex(text.splitlines()[1][15:31]), "little")
            print(f"bits 11 to 41  {header >> 11 & 0x7fffffff:08x}")
            assert f"{header >> 11 & 0x7fffffff:08x}" == text.split()[-1]
    elif sys.argv[1] == "escape":
        out(JAVA + "javac", "-d", tmp, "Escape.java")
        print(out(JAVA + "java", "-cp", tmp, "Escape"), end="")
    else:
        out("clang++", "-std=c++20", "-O2", "account.cpp", "-o", tmp + "/account")
        if sys.argv[1] == "cpp":
            print(out(tmp + "/account"), end="")
        else:
            code = out("objdump", "-d", "--no-show-raw-insn", "--disassemble-symbols=__ZN7Account8withdrawEx", tmp + "/account")
            lines = [line.split(":", 1) for line in code.splitlines() if "\t" in line and "file format" not in line]
            start = int(lines[0][0], 16)
            for at, words in lines:
                words = words.split(";")[0].split("<")[0].split()
                if words[0].startswith("b."):
                    words[1] = f"to {int(words[1], 16) - start}"
                print(f"{int(at, 16) - start:4}  {' '.join(words)}")
