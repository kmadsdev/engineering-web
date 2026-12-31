# Step 3: a third office. Signe's has a cable of its own to Maren's, and that one holds.
from step2 import TWO, report


def majority(office, hears, offices):           # sell if you hear more than half, yourself included
    return hears > offices / 2


THREE = [["Maren", "Signe"], ["Tadeo"]]
if __name__ == "__main__":
    assert report(majority, THREE) == (40, 2)   # Maren and Signe go on, Tadeo waits
    assert report(majority, TWO) == (37, 5)     # with two offices, one is never more than half
