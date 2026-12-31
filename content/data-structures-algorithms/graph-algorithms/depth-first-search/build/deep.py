# Break it: a chain of a million modules. python3 deep.py
from step1 import walk
from step3 import walk_rope

n = 1_000_000
chain = {i: [i + 1] for i in range(n - 1)}
chain[n - 1] = []
try:
    walk(chain, 0)
    print("calls: done")
except RecursionError as error:
    print("calls:    RecursionError,", str(error).split(" while")[0])
came, left = walk_rope(chain)
print(f"own rope: vertex 0 came {came[0]}, left {left[0]:,}. The last one came {came[n - 1]:,}, left {left[n - 1]:,}")
