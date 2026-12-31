# Compiles bitmap.c and starts it: python3 bench.py (measured with .research/lab)
import subprocess
from traps import compiled
print(subprocess.run([compiled("bitmap.c", "-O3")], check=True, capture_output=True, text=True).stdout, end="")
