"""Answer 3: notes that expire. Time is a counter: one call per second."""
from step1 import BAKERY, BOOK
from step2 import building
from step3 import CarefulHost
from step4 import move
NOW, LIFE = 0, 5
class ForgetfulHost(CarefulHost):
    def __init__(self, floor):
        super().__init__(floor); self.written = {}
    def where(self, network, address):
        if NOW - self.written.get((network, address), -LIFE) >= LIFE:       # too old, or never written
            self.notes.pop((network, address), None); self.written[network, address] = NOW
        return super().where(network, address)
h = building(ForgetfulHost)
for NOW in range(12):
    if NOW == 7: move(BAKERY, "10.40.96.15", "floor 7", "floor 9", helpful=False)
    print(NOW, h["floor 2"].send(BAKERY, "10.40.12.7", "10.40.96.15", "flour?"), "| asked", h["floor 2"].asked)
