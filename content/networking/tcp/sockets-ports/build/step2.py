# Step 2: break it. The same table, but a label without the sender's number.
# Run: python3 step2.py four, or python3 step2.py three
import sys
from step1 import Table

class ThreePartTable(Table):
    def label(self, src, sport, dst, dport):
        return (src, dst, dport)

t = Table() if sys.argv[1:] != ["three"] else ThreePartTable()
t.listen("Ansgar", 443)
for game in 4, 5, 6:
    print(f"Cork asks for game {game}:", t.arrive("Cork", game, "Ansgar", 443, f"game {game}: shall we play?", new=True))
t.arrive("Cork", 4, "Ansgar", 443, "game 4: 22 to 18")
t.arrive("Cork", 5, "Ansgar", 443, "game 5: 24 to 20")
for label, cards in t.boards.items(): print(label, cards)
