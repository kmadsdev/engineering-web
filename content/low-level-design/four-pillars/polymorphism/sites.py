# Starts Choose.java and Sites.java: python3 sites.py choose, or: speed, or: decisions
import os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
BIN = next((p for p in ("/opt/homebrew/opt/openjdk@26/bin/", "/opt/homebrew/opt/openjdk/bin/") if os.path.exists(p + "java")), "")
def java(*args):
    r = subprocess.run([BIN + "java", *args], cwd=HERE, capture_output=True, text=True, timeout=60)
    if r.returncode: sys.exit(r.stderr[:1500])
    return r.stdout
def compiled(source, main, *flags):
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run([BIN + "javac", "-d", folder, os.path.join(HERE, source)], check=True, timeout=60)
        return java("-cp", folder, *flags, main)
if __name__ != "__main__": sys.argv = [""]
what = sys.argv[1] if len(sys.argv) == 2 else ""
FLAGS = ["-Xbatch", "-XX:CompileCommand=quiet", "-XX:CompileCommand=dontinline,Sites::total", "-XX:CompileCommand=dontinline,Sites::other"]
if what == "choose": print(compiled("Choose.java", "Choose"), end="")
elif what == "speed": print(compiled("Sites.java", "Sites", *FLAGS), end="")
elif what == "decisions":                                    # what the compiler says about pen.area() in total() and other()
    text = compiled("Sites.java", "Sites", *FLAGS, "-XX:-TieredCompilation", "-XX:+UnlockDiagnosticVMOptions", "-XX:+PrintCompilation", "-XX:+PrintInlining")
    notes = []
    for line in text.splitlines():
        line = " ".join(line.split())
        if line.startswith("phase"):
            print(line.rsplit(" ", 2)[0]); print("\n".join(notes or ["    nothing new"])); notes = []
        elif "::area" in line and "@" in line:
            for part in line.replace("callee changed to ", "\n").replace("\\->", "").split("\n"):
                if "TypeProfile" not in part and "    " + part.strip() not in notes: notes.append("    " + part.strip())
        elif "Sites::total" in line and "made not entrant" in line and "    old code thrown away" not in notes: notes.append("    old code thrown away")
elif __name__ == "__main__": sys.exit("say what: choose, speed or decisions")
