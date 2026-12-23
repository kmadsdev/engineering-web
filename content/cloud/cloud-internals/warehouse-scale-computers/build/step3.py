"""Step 3: every file has three copies. Then the switch of one rack dies."""
import sys
from step2 import Cell, PER_RACK, RACKS

FILES = 10_000


def store(how):
    """Place 10,000 files with three copies each: packed, random or spread."""
    cell, racks_of = Cell(seed=5), []
    for f in range(FILES):
        racks = []
        for copy in range(3):
            if how == "packed" and racks:            # as near as possible: same rack
                avoid = set(range(RACKS)) - {racks[0]}
            else:
                avoid = set(racks) if how == "spread" else ()
            racks.append(cell.place((f, copy), 1, avoid) // PER_RACK)
        racks_of.append(racks)
    return racks_of


if __name__ == "__main__":
    print("                 mean over all 250 racks, one rack dies:")
    print("copies are       0 copies left   1 left   2 left")
    for how in sys.argv[1:] or ["packed", "random", "spread"]:
        racks_of = store(how)
        left = [0, 0, 0, 0]
        for dead in range(RACKS):
            for racks in racks_of:
                left[3 - racks.count(dead)] += 1
        zero, one, two = (n / RACKS for n in left[:3])
        print(f"{how:<10}{zero:>16.2f}{one:>13.2f}{two:>9.1f}")
        assert how != "spread" or zero == one == 0
