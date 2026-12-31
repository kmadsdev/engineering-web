# Step 3: count the holes, first one by one, then all at once
from step1 import active, brazil, paused
from step2 import holes

M1, M2, M4 = 0x5555555555555555, 0x3333333333333333, 0x0F0F0F0F0F0F0F0F

def count_loop(card):
    return sum(1 for _ in holes(card))

def count_tree(x, show=False):                 # 64 places, no loop
    pairs = (x & M1) + (x >> 1 & M1)           # 32 sums of 2 bits
    fours = (pairs & M2) + (pairs >> 2 & M2)   # 16 sums of 4 bits
    bytes_ = (fours + (fours >> 4)) & M4       # 8 sums of 8 bits
    if show:
        print(f"{x:08b} -> {pairs:08b} -> {fours:08b} -> {bytes_:08b}")
    return (bytes_ * 0x0101010101010101 & 2**64 - 1) >> 56     # add the 8 sums

def rank(card, place):                         # holes below this place
    return count_tree(card & ((1 << place) - 1))

if __name__ == "__main__":
    card = active & brazil & ~paused
    print("count", count_tree(card, show=True), " below place 7:", rank(card, 7))
    for x in [0, 180, active, brazil, 2**64 - 1, 0x123456789ABCDEF0]:
        assert count_tree(x) == count_loop(x) == bin(x).count("1")
