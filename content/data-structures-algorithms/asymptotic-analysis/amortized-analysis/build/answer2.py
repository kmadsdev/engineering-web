# answer2.py: the smallest price at which the jar never runs dry, for other growth factors
def price(factor, appends=1_000_000):
    size, capacity, stores, needed = 0, 1, 0, 0.0
    for n in range(1, appends + 1):
        if size == capacity:
            capacity *= factor
            stores += size
            needed = max(needed, (stores + 1) / n)      # the jar is lowest right after a move
        size += 1
        stores += 1
    return needed


for factor in (2, 3, 4):
    print("factor %d: %.3f coins per append, formula 1 + %d/%d" % (factor, price(factor), factor, factor - 1))
    assert price(factor) < 1 + factor / (factor - 1)
