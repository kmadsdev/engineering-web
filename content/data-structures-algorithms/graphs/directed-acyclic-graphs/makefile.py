"""The breakfast as a real Makefile, run by the make of this computer. Run: python3 makefile.py [plan|missing|circle]"""
import pathlib
import subprocess
import sys
import tempfile

GOOD = """\
serve: pancakes table cocoa juice
	cat pancakes table cocoa juice > serve
pancakes: batter
	cat batter > pancakes
batter: milk
	sleep 1; cp milk batter
cocoa: milk dishes
	cat milk dishes > cocoa
table: dishes
	cp dishes table
milk dishes juice:
	echo $@ > $@
"""
MISSING = GOOD.replace("pancakes: batter", "pancakes:").replace("serve: pancakes", "serve: batter pancakes")
CIRCLE = GOOD.replace("pancakes: batter", "pancakes: batter table").replace("dishes juice:\n", "juice:\n") + "dishes: pancakes\n\techo dishes > dishes\n"

def make(text, *words):
    with tempfile.TemporaryDirectory() as folder:
        pathlib.Path(folder, "Makefile").write_text(text)
        print("$ make", *words)
        p = subprocess.run(["make", *words], cwd=folder, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=20,
                           env={"PATH": "/usr/bin:/bin", "LC_ALL": "C"})
        print(p.stdout.decode().rstrip() + f"\n(exit code {p.returncode})")

what = sys.argv[1] if len(sys.argv) > 1 else "plan"
if what == "plan":
    print(GOOD.rstrip())
elif what == "missing":
    make(MISSING, "-j1", "-s")
    make(MISSING, "-j8", "-s")
elif what == "circle":
    make(CIRCLE, "-s")
    make(CIRCLE, "-s", "dishes")
else:
    sys.exit("python3 makefile.py plan, missing or circle")
