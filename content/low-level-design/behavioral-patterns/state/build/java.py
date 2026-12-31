# java.py: finds Java and starts Connection.java
import pathlib, shutil, subprocess, sys, tempfile

def tool(name):
    for path in (f"/opt/homebrew/opt/openjdk/bin/{name}", shutil.which(name)):
        if path and pathlib.Path(path).exists():
            r = subprocess.run([path, "-version"], capture_output=True, text=True)
            words = (r.stdout + r.stderr).replace('"', " ").split()
            number = next((w for w in words if w[0].isdigit()), "0")
            if int(number.split(".")[0].split("-")[0]) >= 21:
                return path
    sys.exit("this step needs Java 21 or later (javac and java), everything else runs without it")

def compile_java(source, folder, name="Connection"):
    """Compiles a program text. Returns the messages of the compiler, or "" if it had none."""
    file = pathlib.Path(folder, name + ".java")
    file.write_text(source)
    r = subprocess.run([tool("javac"), "-d", folder, file.name], cwd=folder, capture_output=True, text=True)
    return r.stderr if r.returncode else ""

def run_java(folder, rows, name="Connection"):
    r = subprocess.run([tool("java"), "-cp", folder, name], input="\n".join(rows) + "\n", capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr)
    return r.stdout.splitlines()

def source(name="Connection"):
    return (pathlib.Path(__file__).resolve().parent / f"{name}.java").read_text()

if __name__ == "__main__":
    rows = [" ".join(sys.argv[1:]) or "open close ready bye"]
    with tempfile.TemporaryDirectory() as folder:
        wrong = compile_java(source(), folder)
        if wrong:
            sys.exit(wrong)
        for event, step in zip(rows[0].split(), run_java(folder, rows)[0].split(";")):
            state, _, action = step.partition(" ")
            print(f"{event:6} -> {state:8} {action}")
