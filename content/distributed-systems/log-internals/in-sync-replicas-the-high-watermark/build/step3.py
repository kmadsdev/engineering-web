# Step 3: a lower limit. With fewer than two on the list nothing is sold. How many slips exist for a line that only Ragnar has?
import sys
from step1 import Clerk
from step2 import Timed, morning

class Limited(Timed):
    minimum = 2
    refused = 0
    def sell(self, text):
        if len(self.in_sync) < self.minimum:
            self.refused += 1                         # "no sale": nothing is written
        else:
            super().sell(text)
    def move_board(self):
        if len(self.in_sync) >= self.minimum:         # and the board stands still
            super().move_board()

def both_stop(minimum):
    ragnar, thora, isidor = Clerk("Ragnar"), Clerk("Thora"), Clerk("Isidor")
    p = Limited(ragnar, [thora, isidor])
    p.minimum = minimum
    for _ in morning(p, thora_stops=104, isidor_stops=100, until=719):    # 5:00:00 to 5:11:59, 120 lots
        pass
    slips = ragnar.board - 1                          # a slip for every line up to the board
    return p, slips, max(0, slips - (thora.end() - 1))

if __name__ == "__main__":
    minimum = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    if not 1 <= minimum <= 3:
        sys.exit("the minimum is 1, 2 or 3")
    p, slips, alone = both_stop(minimum)
    print(f"minimum {minimum}: Ragnar's book ends at {p.leader.end() - 1}, slips up to {slips}, {p.refused} lots refused, "
          f"list: {', '.join(c.name for c in p.in_sync)}")
    print(f"slips for lines that stand in no other book: {alone}")
