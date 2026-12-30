# Exercise 2: "the last line takes the rest", with a voucher of 1.00 over 200 equal lines
from step3 import allocate
def last_takes_rest(total, weights):
    s = sum(weights)
    parts = [(2 * total * w + s) // (2 * s) for w in weights[:-1]]     # rounded, half goes up
    return parts + [total - sum(parts)]
bad, good = last_takes_rest(100, [1] * 200), allocate(100, [1] * 200)
print("last takes the rest: sum", sum(bad), " first line", bad[0], " last line", bad[-1])
print("largest remainder:   sum", sum(good), " first line", good[0], " last line", good[-1])
