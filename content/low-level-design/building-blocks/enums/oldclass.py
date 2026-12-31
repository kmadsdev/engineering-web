# An old Java class meets a new list. Beach.java is compiled once, against the old Flag. Run: python3 oldclass.py
import os, pathlib, shutil, subprocess, tempfile
here = pathlib.Path(__file__).resolve().parent / "build" / "java"  # old/Flag.java, new/Flag.java, Beach.java
brew = "/opt/homebrew/opt/openjdk@26/bin"
path = brew + os.pathsep + os.environ["PATH"] if os.path.isdir(brew) else os.environ["PATH"]
def run(*a): return subprocess.run([shutil.which(a[0], path=path), *map(str, a[1:])], capture_output=True, text=True, timeout=60)
with tempfile.TemporaryDirectory() as d:
    for which in ("old", "new"):
        assert run("javac", "-d", f"{d}/{which}", here / which / "Flag.java").returncode == 0
    assert run("javac", "-cp", f"{d}/old", "-d", f"{d}/app", here / "Beach.java").returncode == 0
    for which in ("old", "new"):
        print(f"--- Beach.class with the {which} list")
        print(run("java", "-cp", f"{d}/app{os.pathsep}{d}/{which}", "Beach").stdout, end="")
    print("--- Beach.java compiled again, with the new list")
    print(run("javac", "-cp", f"{d}/new", "-d", f"{d}/app2", here / "Beach.java").stderr.replace(str(here) + "/", "").strip())
