# Break it: raise Python's limit and ask for 100,000 levels, in a program of its own, because it may die. python3 deep.py
import subprocess, sys

TRY = """import sys; sys.setrecursionlimit(1_000_000)
from step1 import count
from step3 import chain
print(count(chain(100_000)), "animal, 100,000 levels deep")"""

if __name__ == "__main__":
    child = subprocess.run([sys.executable, "-c", TRY], capture_output=True, text=True, timeout=60)
    print("Python", sys.version.split()[0])
    print(child.stdout.strip() or "no answer and no error message:", end=" ")
    print("ended normally" if child.returncode == 0 else f"ended by signal {-child.returncode}")
