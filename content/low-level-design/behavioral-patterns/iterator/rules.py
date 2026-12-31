# The same task in three languages: take Mia, Mona and Milo out while walking.
# Run: python3 rules.py     (needs java 21 or newer and node for its second and third part)
import os
import re
import shutil
import subprocess
import sys

NAMES = ["Ada", "Mia", "Mona", "Nuri", "Milo", "Olga"]
HERE = os.path.dirname(os.path.abspath(__file__))


def show(what, names, work):
    end = ""
    try:
        work()
    except RuntimeError as error:
        end = f"  RuntimeError: {error}"
    print(f"{what:38} {' '.join(sorted(names))}{end}")


def delete_in(names, take_out):
    def work():
        for name in names:
            if name.startswith("M"):
                take_out(name)
    return work


def from_the_back(names):
    for i in reversed(range(len(names))):
        if names[i].startswith("M"):
            del names[i]


def swap(register):
    for name in register:
        if name == "Ada":
            del register["Olga"]
            register["Zeno"] = None


def python():
    names = list(NAMES)
    show("list, for with remove", names, delete_in(names, names.remove))
    names = list(NAMES)
    show("list, for over a copy", names, lambda: [names.remove(n) for n in list(names) if n[0] == "M"])
    names = list(NAMES)
    show("list, from the back by index", names, lambda: from_the_back(names))
    register = dict.fromkeys(NAMES)
    show("dict, for with pop", register, delete_in(register, register.pop))
    register = dict.fromkeys(NAMES)
    show("dict, at Ada: Olga out, Zeno in", register, lambda: swap(register))


def java():
    for path in ["/opt/homebrew/opt/openjdk/bin/java", shutil.which("java")]:
        if path and os.path.exists(path):
            text = subprocess.run([path, "-version"], capture_output=True, text=True).stderr
            found = re.search(r'version "(\d+)', text)
            if found and int(found[1]) >= 21:
                return path, found[1]
    sys.exit("This part needs Java 21 or newer.")


if __name__ == "__main__":
    print("== Python", sys.version.split()[0])
    python()
    path, version = java()
    print("== Java", version, flush=True)
    subprocess.run([path, "Rules.java"], cwd=HERE, check=True)
    node = shutil.which("node") or sys.exit("This part needs Node.")
    print("== Node", subprocess.run([node, "--version"], capture_output=True, text=True).stdout.strip(), flush=True)
    subprocess.run([node, "rules.js"], cwd=HERE, check=True)
