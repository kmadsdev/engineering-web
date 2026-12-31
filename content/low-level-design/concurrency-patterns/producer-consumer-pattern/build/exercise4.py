# Exercise 4: a child falls silent, and the others go on. The last one to leave closes the plate.
from threading import Lock, Thread
from step3 import Closed, ClosingPlate

plate, lock, at_table, eaten, lost = ClosingPlate(5, "wait"), Lock(), [3], [], []

def child(allergic_to):
    in_hand = None
    try:
        for in_hand in plate:
            if in_hand in allergic_to:
                raise ValueError(in_hand)
            with lock:
                eaten.append(in_hand)
    except ValueError:
        lost.append(in_hand)                    # taken, not eaten: put it back, or write it down
    finally:
        with lock:
            at_table[0] -= 1
            last = at_table[0] == 0
        if last:
            plate.close()

for bad in ({7}, {7, 11, 15}):
    plate, at_table[0] = ClosingPlate(5, "wait"), 3
    eaten.clear(); lost.clear()
    crowd = [Thread(target=child, args=(bad,)) for _ in range(3)]
    for c in crowd:
        c.start()
    placed = 0
    try:
        for n in range(1, 41):
            plate.put(n)
            placed = n
        plate.close()
        end = "all 40 placed"
    except Closed:
        end = "Magnus learns that nobody is left"
    for c in crowd:
        c.join()
    assert placed == len(eaten) + len(lost) + len(plate.row)
    print(f"{len(lost)} of 3 children leave: {end}. In a dead hand: {sorted(lost)}")
