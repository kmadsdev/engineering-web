# A number or name that isn't on the list, in four languages. Run: python3 borders.py
import os, pathlib, shutil, subprocess, sys, tempfile
here = pathlib.Path(__file__).resolve().parent
env = dict(os.environ)
path = os.environ["PATH"] + os.pathsep + "/opt/homebrew/bin"
if sys.platform == "darwin": env["SDKROOT"] = subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip()
def run(*a):
    r = subprocess.run([*map(str, a)], capture_output=True, text=True, env=env, timeout=60)
    return r.stdout + r.stderr
with tempfile.TemporaryDirectory() as d:
    run("clang++", "-std=c++20", "-o", d + "/bytes", here / "bytes.cpp")
    print(run(d + "/bytes", "borders"), end="")
    pathlib.Path(d, "old.cpp").write_text("enum Flag { GREEN = 1, YELLOW, RED };\nconstexpr Flag f = static_cast<Flag>(4);\n")
    print("4 in enum Flag { GREEN = 1, YELLOW, RED }:", next(l for l in run("clang++", "-std=c++20", "-c", "-o", d + "/x", d + "/old.cpp").splitlines() if "outside" in l).split(": ", 1)[1])
PY = """
import enum, sys
class Status(enum.Enum): CREATED = 1; PAID = 2
class Color(enum.IntEnum): RED = 3
def show(text):
    try: got = repr(eval(text))
    except Exception as e: got = type(e).__name__ + ": " + str(e).splitlines()[0]
    print("  %-14s %s" % (text, got))
print("Python " + sys.version.split()[0])
for text in ("Status(6)", "6 in Status", "Status.PAID == 2", "Color.RED == 3", "str(Color.RED)"): show(text)
"""
for python in dict.fromkeys(filter(None, ("/usr/bin/python3", shutil.which("python3.15", path=path)))):
    print(run(python, "-c", PY), end="")
JS = """
const Status = Object.freeze({CREATED: 1, PAID: 2});
const name = n => Object.keys(Status).find(k => Status[k] === n);
console.log("Node " + process.version);
console.log("  Status.CHARGED_BACK ", Status.CHARGED_BACK);
console.log("  name(6)             ", name(6));
"""
if shutil.which("node", path=path): print(run(shutil.which("node", path=path), "-e", JS), end="")
