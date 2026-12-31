# Joins n parts of 10 letters in Python, Java, C++ and JavaScript. Run: python3 joining.py
# It starts Join.java, join.cpp and join.js, and leaves out what isn't installed.
import os, shutil, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
COUNTS = [10_000, 20_000, 40_000]
PART = "Zoe & Finn"

def plus(n):
    s = ""
    for _ in range(n):
        s += PART
    return s

def shared(n):
    s = ""
    for _ in range(n):
        old = s                      # a second name for the text, as in: lines.append(s)
        s += PART
    return s

def attribute(n):
    class Card:
        text = ""
    card = Card()
    for _ in range(n):
        card.text += PART            # the text belongs to an object, not to a plain local variable
    return card.text

def join(n):
    parts = []
    for _ in range(n):
        parts.append(PART)
    return "".join(parts)

def best(way, n):
    times = []
    for _ in range(5):
        t = time.perf_counter()
        assert len(way(n)) == 10 * n
        times.append((time.perf_counter() - t) * 1e3)
    return min(times)

print("parts of 10 letters, ms   " + "".join("%11s" % format(n, ",") for n in COUNTS) + "   x2 parts")
def row(name, times):
    print("%-26s" % name + "".join("%11.2f" % t for t in times) + "%8.1f x" % (times[2] / times[1]))

for name, way in (("Python s += part", plus), ("Python, s has two names", shared), ("Python card.text += part", attribute), ("Python ''.join", join)):
    row(name, [best(way, n) for n in COUNTS])
java = next((j for j in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")) if j and os.path.exists(j)), None)
node = next((n for n in (shutil.which("node"), "/opt/homebrew/bin/node") if n and os.path.exists(n)), None)
folder = tempfile.TemporaryDirectory()
program = os.path.join(folder.name, "join")
cc = (["xcrun", "--sdk", "macosx"] if shutil.which("xcrun") else []) + ["c++"]
if shutil.which(cc[0]):
    subprocess.run(cc + ["-std=c++17", "-O2", "-o", program, os.path.join(HERE, "join.cpp")], check=True)
commands = [[java, os.path.join(HERE, "Join.java")], [program if os.path.exists(program) else None], [node, os.path.join(HERE, "join.js")]]
for command in commands:
    if command[0]:
        out = subprocess.run(command + [str(n) for n in COUNTS], capture_output=True, text=True, timeout=60).stdout
        for line in out.splitlines():
            name, *times = line.strip(",").split(",")
            row(name, [float(t) for t in times])
