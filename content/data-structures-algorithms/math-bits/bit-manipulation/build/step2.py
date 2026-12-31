# Step 2: visit only the holes, the lowest one first
from step1 import NAMES, active, brazil, paused

def lowest(card):
    return (card & -card).bit_length() - 1     # the place of the lowest hole

def holes(card):
    while card:
        yield lowest(card)
        card &= card - 1                       # cover the lowest hole

if __name__ == "__main__":
    card = active & brazil & ~paused
    turns = 0
    while card:
        place = lowest(card)
        print(f"{card:08b} & {card - 1:08b} = {card & (card - 1):08b}   place {place}  {NAMES[place]}")
        card &= card - 1
        turns += 1
    print(turns, "turns instead of 16")
    assert list(holes(180)) == [2, 4, 5, 7] and list(holes(0)) == []
