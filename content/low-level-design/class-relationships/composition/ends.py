# The order of the end in three languages: python3 ends.py order, half or del
import os, shutil, subprocess, sys, tempfile

what = sys.argv[1] if len(sys.argv) == 2 else ""
if what not in ("order", "half", "del"):
    sys.exit("usage: python3 ends.py order | half | del")
here = os.path.dirname(os.path.abspath(__file__))
said = []

class Part:
    def __init__(self, name, broken=False):
        self.name = name
        if broken:
            said.append(f"  {name}: failed")
            raise ValueError(name)
        said.append(f"  + {name}")
    def __enter__(self): return self
    def __exit__(self, *error): said.append(f"  - {self.name}")

class Loud:                                    # the same with __del__ instead of with
    def __init__(self, name): self.name = name
    def __del__(self): print("  -", self.name)

class Boat:
    def __init__(self):
        self.hull, self.stove, self.gas, self.cable = map(Loud, ("hull", "stove", "gas bottle", "cable"))

def python(broken):
    try:
        with Part("hull"), Part("stove"), Part("gas bottle", broken), Part("cable"):
            said.append("  boat ready")
    except ValueError as error:
        said.append(f"  caught: no {error}")
    return list(said)

def java():
    for path in ("/opt/homebrew/opt/openjdk@26/bin/java", shutil.which("java")):
        if path and os.path.exists(path) and subprocess.run([path, "-version"], capture_output=True).returncode == 0:
            return path

def show(columns):
    for name, lines in columns.items():
        print(f"{name:17}" + ", ".join(line.strip() for line in lines))

if what == "del":
    print("Python", sys.version.split()[0])
    boat = Boat()
    second = boat
    print("del boat, but a second name still leads to it:")
    del boat
    print("  nothing happens")
    print("the second name goes too:")
    del second
    sys.exit()
word = [what] if what == "half" else []
columns = {"Python: with": python(what == "half")}
with tempfile.TemporaryDirectory() as folder:
    compiler = ["xcrun", "--sdk", "macosx", "c++"] if shutil.which("xcrun") else ["c++"]
    subprocess.run(compiler + ["-std=c++20", os.path.join(here, "ends.cpp"), "-o", folder + "/ends"], check=True)
    columns["C++: members"] = subprocess.run([folder + "/ends"] + word, capture_output=True, text=True, timeout=20).stdout.splitlines()
if java():
    columns["Java: try (...)"] = subprocess.run([java(), os.path.join(here, "Ends.java")] + word, capture_output=True, text=True, timeout=60).stdout.splitlines()
show(columns)
