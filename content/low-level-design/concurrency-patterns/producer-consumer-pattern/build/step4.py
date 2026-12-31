# Step 4: two plates in a row. Oriane puts jam on, Pepijn eats, and at first he doesn't.
from threading import Event, Thread
from time import sleep
from step3 import ClosingPlate

plain, jam = ClosingPlate(5, "wait"), ClosingPlate(5, "wait")
hungry, held, eaten = Event(), [], []

def magnus():
    for n in range(1, 31):
        held.append(n)                          # out of the pan, in his hand
        plain.put(n)
    plain.close()

def oriane():
    for n in plain:
        jam.put(f"{n}+jam")
    jam.close()                                 # only now: her own last one is on the plate

def pepijn():
    hungry.wait()
    for n in jam:
        eaten.append(n)

def stands_still():
    """Both plates are full, and Magnus and Oriane each wait with one in the hand."""
    with plain.lock, jam.lock:
        return (len(plain.row) == len(jam.row) == 5
                and plain.offered == jam.offered + len(plain.row) + 1 and len(held) == plain.offered + 1)

crowd = [Thread(target=who) for who in (magnus, oriane, pepijn)]
for t in crowd:
    t.start()
while not stands_still():
    sleep(0.001)                                # look again in a millisecond
print("Pepijn isn't hungry yet")
print(f"  plate with jam: {len(jam.row)}   Oriane's hand: 1   plain plate: {len(plain.row)}   Magnus's hand: 1")
print(f"  made: {len(held)} of 30, then everybody stands still")
hungry.set()
for t in crowd:
    t.join()
print(f"Pepijn eats: {len(eaten)} arrived, the last one is {eaten[-1]}")
