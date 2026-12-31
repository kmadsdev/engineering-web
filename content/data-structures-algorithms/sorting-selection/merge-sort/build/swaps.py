"""How far do two rankings disagree? Counted during a merge. Run: python3 swaps.py"""
import itertools

def swaps(places):
    """Returns the sorted list and the number of pairs that stand the wrong way round."""
    if len(places) < 2:
        return places, 0
    half = len(places) // 2
    left, a = swaps(places[:half])
    right, b = swaps(places[half:])
    out, count, i, j = [], a + b, 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])            # it jumps over all that still wait on the left
            j += 1
            count += len(left) - i
    return out + left[i:] + right[j:], count

for n in range(7):                          # against counting all pairs
    for p in itertools.product(range(3), repeat=n):
        assert swaps(list(p))[1] == sum(a > b for a, b in itertools.combinations(p, 2))
print("Luz's favorites as Ferdinand ranks them: 2 1 5 3 4")
print(swaps([2, 1, 5, 3, 4])[1], "of 10 pairs stand the other way round")
