"""Step 4: Rosa moves. First nobody helps, then the old floor does."""
import sys
from step1 import BAKERY, LAWYERS, BOOK
from step2 import HOSTS, building
from step3 import CarefulHost

class HelpfulHost(CarefulHost):
    def __init__(self, floor):
        super().__init__(floor)
        self.moved = {}                             # who left this floor, and where to
    def not_here(self, network, src, dst, words, came_from):
        if (network, dst) not in self.moved: return super().not_here(network, src, dst, words, came_from)
        new = self.moved[network, dst]
        HOSTS[came_from].notes[network, dst] = new                      # "correct your note"
        return f"{self.floor}: she's on {new} now | " + HOSTS[new].deliver(network, src, dst, words)

def move(network, address, old, new, helpful):
    HOSTS[new].desks[network, address] = HOSTS[old].desks.pop((network, address))
    BOOK[network, address] = new                    # the book is right at once
    if helpful: HOSTS[old].moved[network, address] = new

if __name__ == "__main__":
    helpful = "helpful" in sys.argv
    h = building(HelpfulHost)
    for call in range(1, 5):
        if call == 2: move(BAKERY, "10.40.96.15", "floor 7", "floor 9", helpful)
        print("call", call, "|", h["floor 2"].send(BAKERY, "10.40.12.7", "10.40.96.15", "flour?"))
    print("the book says", BOOK[BAKERY, "10.40.96.15"], "| the note says", h["floor 2"].notes[BAKERY, "10.40.96.15"])
