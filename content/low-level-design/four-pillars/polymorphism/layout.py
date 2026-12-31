# Compiles layout.cpp and prints what it finds in memory: python3 layout.py
from tools import run
print(run("layout.cpp", flags=["-std=c++17"]), end="")
