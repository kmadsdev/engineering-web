from step1 import SIZE, load, store
from step3 import Array

choir = Array()
for number in range(16):
    choir.append(100 + number)
note = choir.block + SIZE * 12               # an address, taken before the move
print("the note leads to", note, "and there is", load(note))

choir.append(116)                            # the 17th: everybody moves
chess = Array()
for number in range(16):
    chess.append(900 + number)
print("the choir sits at", choir.block, "- the note still leads to", note)
print("there is now", load(note))
store(note, 0)                               # Ben hands over the sandwich
print("chess, seat 12:", chess.get(12), "  choir, seat 12:", choir.get(12))
