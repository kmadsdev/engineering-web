# Exercise 3: where do the fields go, and how large is the object?
def layout(*sizes):
    place, places = 0, []
    for size in sizes:
        place += -place % size         # skip to the next multiple of the field's size
        places.append(place)
        place += size
    widest = max(sizes)
    return places, place + -place % widest

for name, sizes in ("id, balance, currency, status", (8, 8, 4, 1)), ("status, id, currency, balance", (1, 8, 4, 8)), ("the first, and a limit of 4 ", (8, 8, 4, 1, 4)):
    places, size = layout(*sizes)
    print(f"{name:30} at {places}, size {size}, empty {size - sum(sizes)}")
