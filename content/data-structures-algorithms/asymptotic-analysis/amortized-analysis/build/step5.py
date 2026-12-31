# step5.py: every row of up to 10 operations, held against the promise after each step
from itertools import product
from step3 import ShrinkingArray


def potential(array):
    size, capacity = array.size, len(array.buffer)
    return 2 * size - capacity if 2 * size >= capacity else capacity / 2 - size


def play(rule, row):
    """What the row cost, and whether a step or the sum so far was dearer than promised."""
    array = ShrinkingArray(rule)
    promised, dear_step, dear_sum = potential(array), False, False
    for operation in row:
        stores, before = array.stores, potential(array)
        if operation == "+":
            array.append("stamp")
        elif array.size:
            array.pop()
        else:
            return None                         # nothing to take out: not a row
        price = 3 if operation == "+" else 2
        promised += price
        assert potential(array) >= 0
        dear_step |= array.stores - stores + potential(array) - before > price
        dear_sum |= array.stores > promised
    return array.stores, dear_step, dear_sum


for rule in ("quarter", "half"):
    results = []
    for length in range(1, 11):
        for row in product("+-", repeat=length):
            result = play(rule, row)
            if result:
                results.append(result + ("".join(row),))
    dearest = max(results)
    print("shrink at a", rule)
    print("  %d rows, a step above its price in %d, a sum above the promise in %d" % (
        len(results), sum(r[1] for r in results), sum(r[2] for r in results)))
    print("  the dearest: %s with %d stores" % (dearest[3], dearest[0]))
