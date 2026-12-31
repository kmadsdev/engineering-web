# Break it: a path isn't only slow. A function that calls itself needs one open call per level. python3 too_deep.py
from step1 import garden
from step2 import in_order

def levels(node): return 1 + max(levels(node.left), levels(node.right)) if node else 0

for roses in 200, 5_000:
    path = garden(range(roses))                           # in the order of the delivery note
    try: answer = levels(path)
    except RecursionError as error: answer = f"RecursionError: {error}"
    print(roses, "roses, levels:", answer)
    print(roses, "roses, in_order with its own list:", sum(1 for _ in in_order(path)))
