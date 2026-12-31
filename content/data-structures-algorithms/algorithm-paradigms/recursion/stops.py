# How deep does each language go here, and what does it say at the end? python3 stops.py (macOS, about 10 s; cc, gcc-16, java, node)
import json, os, shutil, signal, subprocess, sys, tempfile

SDK = "/Library/Developer/CommandLineTools/SDKs/MacOSX26.5.sdk"
if os.path.isdir(SDK): os.environ["SDKROOT"] = SDK        # on this Mac the newest SDK breaks cc
here = os.path.dirname(os.path.abspath(__file__))
find = lambda *names: next((n for n in names if shutil.which(n)), None)
JAVA = find("/opt/homebrew/opt/openjdk@26/bin/java", "java")
GCC, NODE = find("gcc-16", "/opt/homebrew/bin/gcc-16"), find("node", "/opt/homebrew/bin/node")
JSC = find("/System/Library/Frameworks/JavaScriptCore.framework/Versions/Current/Helpers/jsc")

def run(*command, text=None):                            # (output lines, how it ended). Nobody gets more than 20 s
    p = subprocess.run(command, capture_output=True, text=True, timeout=20, input=text)
    return p.stdout.split("\n"), signal.Signals(-p.returncode).name if p.returncode < 0 else (p.stderr.strip() or "ok")

def deepest(works, high):                                # halve the distance between "works" and "doesn't"
    low = 1
    while high - low > 1:
        middle = (low + high) // 2
        low, high = (middle, high) if works(middle) else (low, middle)
    return low

def python(f, high):
    said = ""
    def works(n):
        nonlocal said
        try: f(n); return True
        except RecursionError as e: said = f"RecursionError: {e}"; return False
    return deepest(works, high), said

def down(n): return 0 if n == 0 else 1 + down(n - 1)
def walk(n, total): return total if n == 0 else walk(n - 1, (total * 31 + n) % 1000003)
def sqlite(query):
    lines, end = run("/usr/bin/sqlite3", ":memory:", text=query)
    return lines[0] if end == "ok" else end.split("\n")[0]

deep, tail = [], []
with tempfile.TemporaryDirectory() as folder:
    subprocess.run(["cc", "-O2", os.path.join(here, "depth.c"), "-o", folder + "/deep"], check=True)
    (most, *_), _ = run(folder + "/deep", "0")
    _, crash = run(folder + "/deep", "crash")
    deep.append(("C, clang -O2", int(most), f"killed by {crash}, prints nothing"))
    for compiler in ("cc", GCC):
        for level in ("-O0", "-O2"):
            if not compiler: continue
            subprocess.run([compiler, level, os.path.join(here, "tail.c"), "-o", folder + "/tail"], check=True)
            lines, end = run(folder + "/tail")
            tail.append((f"C, {'clang' if compiler == 'cc' else 'GCC 16'} {level}", "finished" if end == "ok" else f"killed by {end}"))
for name, command in (("Java 26, first run", [JAVA, os.path.join(here, "Stops.java")]), ("JavaScript, Node.js 26", [NODE, os.path.join(here, "stops.js")]), ("JavaScript, Safari", [JSC, os.path.join(here, "stops.js")])):
    lines, _ = run(*command)
    level, said = lines[0].split("|")
    deep.append((name, int(level), said))
    tail.append((name.replace(", first run", ""), lines[1].split(" ")[0] if lines[1].startswith("finished") else lines[1]))
    if "Script" in name: deep.append((name + ", JSON.parse", None, lines[2]))
deep.append(("Python, own functions", *python(down, 10**4)))
deep.append(("Python, json.loads", *python(lambda n: json.loads("[" * n + "]" * n), 10**6)))
try: walk(10**7, 0); tail.append(("Python 3.14", "finished"))
except RecursionError as e: tail.append(("Python 3.14", f"RecursionError: {e}"))
plus = lambda n: "select " + "1+" * n + "1;"
array = lambda n: f"select json('{'[' * n}{']' * n}');"
deep.append(("SQL, SQLite, 1+1+1+...", deepest(lambda n: sqlite(plus(n)) == str(n + 1), 10**4), sqlite(plus(5000))))
deep.append(("SQL, SQLite, json()", deepest(lambda n: sqlite(array(n)).startswith("["), 10**4), sqlite(array(5000))))
rows = sqlite("with recursive t(n) as (select 1 union all select n + 1 from t where n < 1000000) select max(n) from t;")
deep.append(("SQL, SQLite, with recursive", None, f"{int(rows):,} rounds: no error"))

print(f"{'deepest level that works':32}{'levels':>10}   one level more")
for name, level, said in deep: print(f"{name:32}{f'{level:,}' if level else '-':>10}   {said}")
print("\n10,000,000 calls, each the last act of the one before")
for name, said in tail: print(f"{name:32}{said}")
