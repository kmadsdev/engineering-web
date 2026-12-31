# Asks five languages how long the same three texts are. Run: python3 lengths.py
# A language that isn't installed is left out. Needs nothing else.
import os, shutil, subprocess, sys, tempfile, unicodedata

one, two = "Zo\u00eb", "Zoe\u0308"
family = "\U0001F468\u200D\U0001F469\u200D\U0001F467\u200D\U0001F466"
texts = [one, two, family]
assert unicodedata.normalize("NFD", one) == two and one != two

JS = "console.log(process.argv.slice(1).map(s => s.length).join(' '))"
JAVA = """class L { public static void main(String[] a) {
  for (String s : a) System.out.print(s.length() + " "); } }"""
C = """#include <stdio.h>
#include <string.h>
int main(int n, char **a) { for (int i = 1; i < n; i++) printf("%zu ", strlen(a[i])); }"""
SWIFT = 'print(CommandLine.arguments.dropFirst().map { String($0.count) }.joined(separator: " "))'

def ask(folder, name, source, build, start):
    path = os.path.join(folder, name)
    with open(path, "w") as f:
        f.write(source)
    if build:
        subprocess.run(build + [path, "-o", path + ".out"], check=True, capture_output=True)
        start = [path + ".out"]
    else:
        start = start + [path]
    # one text at a time, by its code points, so that no shell changes it
    out = subprocess.run(start + texts, capture_output=True, text=True, env=dict(os.environ, LC_ALL="en_US.UTF-8"))
    return [int(x) for x in out.stdout.split()]

sdk = ["xcrun", "--sdk", "macosx"] if shutil.which("xcrun") else []
java = next((j for j in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")) if j and os.path.exists(j)), None)
node = next((n for n in (shutil.which("node"), "/opt/homebrew/bin/node") if n and os.path.exists(n)), None)
rows = [("C strlen(s)", "bytes", None), ("Python len(s)", "code points", [len(t) for t in texts])]
print("%-22s %-14s %10s %10s %7s" % ("asked", "counts", "1-piece ë", "2-piece ë", "family"))
with tempfile.TemporaryDirectory() as folder:
    jobs = [("C strlen(s)", "bytes", "l.c", C, sdk + ["cc"], None),
            ("Java s.length()", "UTF-16 units", "L.java", JAVA, None, [java, "-Dfile.encoding=UTF-8"] if java else None),
            ("JavaScript s.length", "UTF-16 units", "l.js", None, None, None),
            ("Swift s.count", "graphemes", "l.swift", SWIFT, sdk + ["swiftc"], None)]
    for name, unit, file, source, build, start in jobs:
        try:
            if name.startswith("JavaScript"):
                out = subprocess.run([node or "node", "-e", JS] + texts, capture_output=True, text=True)
                got = [int(x) for x in out.stdout.split()]
            elif not build and not start:
                continue
            else:
                got = ask(folder, file, source, build, start)
        except (OSError, subprocess.CalledProcessError):
            continue
        if len(got) == 3:
            print("%-22s %-14s %10d %10d %7d" % (name, unit, *got))
        if name.startswith("C "):
            print("%-22s %-14s %10d %10d %7d" % (rows[1][0], rows[1][1], *rows[1][2]))
for t, name in zip(texts, ("one piece", "two pieces", "family")):
    print("\n%-10s UTF-8  %s" % (name, t.encode().hex(" ")))
    print("%-10s UTF-16 %s" % ("", t.encode("utf-16-be").hex(" ", 2)))
