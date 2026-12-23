"""Step 3: a notepad for the sender, and the second look for the receiver."""
from step1 import BAKERY, LAWYERS, BOOK
from step2 import HOSTS, Host, building, wrap, unwrap

class CarefulHost(Host):
    def __init__(self, floor):
        super().__init__(floor)
        self.notes, self.asked = {}, 0
    def where(self, network, address):              # the notepad first, then the book
        if (network, address) not in self.notes:
            self.asked += 1
            self.notes[network, address] = BOOK.get((network, address))
        return self.notes[network, address]
    def send(self, network, src, dst, words):
        if (network, src) not in self.desks: return f"{self.floor}: refused, {src} isn't my guest"
        floor = self.where(network, dst)
        if floor is None: return f"{self.floor}: nobody has {dst} in network {network}"
        self.wire.sendto(wrap(network, src, dst, words), HOSTS[floor].wire.getsockname())
        return HOSTS[floor].receive()
    def receive(self):
        data, sender = self.wire.recvfrom(2048)
        network, src, dst, words = unwrap(data)
        came_from = next(h.floor for h in HOSTS.values() if h.wire.getsockname() == sender)
        if self.where(network, src) != came_from:   # a note can be old: ask once more before the alarm
            self.notes.pop((network, src))
            if self.where(network, src) != came_from: return f"{self.floor}: ALARM, {src} doesn't live on {came_from}"
        if (network, dst) not in self.desks: return self.not_here(network, src, dst, words, came_from)
        return self.deliver(network, src, dst, words)
    def not_here(self, network, src, dst, words, came_from):
        return f"{self.floor}: dropped, no {dst} of network {network} here"
    def deliver(self, network, src, dst, words):
        return f"{self.floor}: {self.desks[network, dst]} hears '{words}'"

if __name__ == "__main__":
    h = building(CarefulHost)
    iris = (BAKERY, "10.40.12.7", "10.40.96.15")
    for words in ("flour?", "sugar?"):
        print(h["floor 2"].send(*iris, words), "| questions to the book:", h["floor 2"].asked)
    print(h["floor 2"].send(BAKERY, "10.40.12.99", "10.40.96.15", "it's me"))       # an invented sender
    h["floor 9"].desks[BAKERY, "10.40.12.7"] = "a thief"                            # a host that lies
    print(h["floor 9"].send(*iris, "the recipe?"))
