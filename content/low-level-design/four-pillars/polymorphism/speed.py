# Compiles and starts the measurements: .research/lab python3 speed.py kinds, or: repeat (kinds.c), or: designs (designs.cpp)
import sys
from tools import run
what = sys.argv[1] if len(sys.argv) == 2 else ""
if what in ("kinds", "repeat"): print(run("kinds.c", what), end="")
elif what == "designs": print(run("designs.cpp", flags=["-std=c++17"]), end="")
else: sys.exit("say what: kinds, repeat or designs")
