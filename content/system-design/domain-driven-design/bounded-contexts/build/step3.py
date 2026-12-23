"""Step 3: Goods writes down what it needs from the note, as a test that Buying runs before each release."""
import sys
from step2 import SHOE, Parcel, parcel_from, placed


def placed_new(order):                         # Buying tidies up its words
    note = placed(order)
    for line in note["lines"]:
        line["qty"] = line.pop("quantity")
    return note


def goods_test(make_note):
    want = Parcel(8412907, 3, 1600, "Lindenstr. 12, Bremen")
    try:
        got = parcel_from(make_note(SHOE))
    except KeyError as missing:
        return f"RED: Goods needs the field {missing}"
    return "green" if got == want else f"RED: wanted {want}, got {got}"


if __name__ == "__main__":
    print("note of today:  ", goods_test(placed))
    if "rename" in sys.argv:
        print("note after rename:", goods_test(placed_new))
        print("The release is stopped.")
