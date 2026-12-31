# How often is the innermost box laid out? Boxes inside boxes, each one measures its child and then places it. python3 twice.py
def lay_out(depth, passes, cache, count):
    count[0] += 1
    if depth == 1:
        return
    for this_pass in range(passes):
        if cache is None:
            lay_out(depth - 1, passes, cache, count)
        elif (depth, this_pass) not in cache:    # an answer that is already known is not computed again
            cache.add((depth, this_pass))
            lay_out(depth - 1, passes, cache, count)

def visits(depth, passes, cached=False):
    count = [0]
    lay_out(depth, passes, set() if cached else None, count)
    return count[0]

print("boxes  one pass  two passes  two passes, remembered")
for depth in (1, 2, 3, 5, 10, 15, 20):
    a, b, c = visits(depth, 1), visits(depth, 2), visits(depth, 2, cached=True)
    assert (a, b, c) == (depth, 2 ** depth - 1, 2 * depth - 1)
    print(f"{depth:>5} {a:>9} {b:>11,} {c:>23}")
