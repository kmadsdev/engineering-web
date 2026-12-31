# One row instead of a table. python3 step6.py, and python3 step6.py up for the wrong direction
import sys
from step5 import THINGS, fill

def one_row(things, limit, up=False, show=False):
    if limit < 0 or any(kilos < 0 for _, kilos, _ in things):
        raise ValueError("no negative weights")
    row = [0] * (limit + 1)
    for name, kilos, worth in things:
        places = range(kilos, limit + 1)                # the places where the thing fits
        for c in places if up else reversed(places):
            row[c] = max(row[c], row[c - kilos] + worth)
        if show:
            print(f"+ {name:9}", *(f"{x:2}" for x in row))
    return row

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["up"]):
        sys.exit("python3 step6.py, or python3 step6.py up")
    up = sys.argv[1:] == ["up"]
    print("kilos      ", *(f"{c:2}" for c in range(8)))
    row = one_row(THINGS, 7, up, show=True)
    print("the table of step 5 says", fill(THINGS, 7)[-1][-1], "and this row says", row[-1])
