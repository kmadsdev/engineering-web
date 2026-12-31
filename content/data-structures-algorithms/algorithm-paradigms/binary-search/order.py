# Sorted by one rule, searched by another.
import subprocess, os, shutil, sys, json
sys.path.insert(0, "build")
from step2 import contains as found

numbers = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
node = next((p for p in ["/opt/homebrew/bin/node"] if os.path.exists(p)), shutil.which("node")) or sys.exit("Node isn't installed")
js = json.loads(subprocess.run([node, "-e", f"console.log(JSON.stringify({numbers}.sort()))"], capture_output=True, text=True, check=True).stdout)
print("JavaScript's sort() without a rule:", js)
def broken(a): return next((f"{a[i]!r} stands before {a[i + 1]!r}, position {i}" for i in range(len(a) - 1) if not a[i] <= a[i + 1]), "nothing")
print("the walk that finds the fault: ", broken(js))
print("searched as numbers, found:    ", [x for x in numbers if found(js, x)])
print("searched as numbers, missed:   ", [x for x in numbers if not found(js, x)])

as_in_a_dictionary = lambda w: w.lower().replace("é", "e")
cakes = sorted(["apple pie", "éclair", "muffin", "scone", "Zopf", "eggnog", "fudge", "tart"], key=as_in_a_dictionary)
print("sorted as in a dictionary:     ", cakes)
print("the walk that finds the fault: ", broken(cakes))
print("searched by character codes, missed:", [w for w in cakes if not found(cakes, w)])
