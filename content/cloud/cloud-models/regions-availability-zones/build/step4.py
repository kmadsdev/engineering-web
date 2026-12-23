"""Step 4: a copy in a second region, by parcel or with every order."""
from step2 import FLUSH, Copy, one_way
from step3 import END, FAIL, GAP, SWITCH, run, show, zones
def run_two_regions(every):
    """Region R1 disappears. every = ms between two parcels to R2, 0 = each order waits for R2."""
    copies, r2 = zones(), Copy("R2", "D", "R2")
    ms = run(copies, 2, lambda c: False)[0]
    far = one_way(copies[0], r2)
    if every == 0:
        ms = max(ms, far + FLUSH + far)
    lost = refused = 0
    for n in range(int(END / GAP)):
        tick = n * GAP + ms             # the buyer sees the green tick
        parcel = tick if every == 0 else -(-tick // every) * every
        if tick < FAIL <= parcel:
            lost += 1                   # it was confirmed, and its parcel never left
        elif FAIL <= tick < FAIL + SWITCH:
            refused += 1
    return ms, lost, refused

if __name__ == "__main__":
    for text, every in [("a parcel every minute", 60_000), ("a parcel every second", 1000), ("R2 answers every order", 0)]:
        show(text, run_two_regions(every))
