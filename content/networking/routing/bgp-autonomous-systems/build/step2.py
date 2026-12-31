# Step 2: money. A way over a village that pays you beats a shorter one, and nobody carries letters for free.
# Run: python3 step2.py, or python3 step2.py leak
import sys
from collections import deque

NUMBER = {"Arden": 64500, "Brook": 64501, "Corrie": 64502, "Dunmore": 64503, "Elder": 64504, "Fenn": 64505}
PAYS = [("Arden", "Brook"), ("Arden", "Fenn"), ("Brook", "Corrie"), ("Corrie", "Dunmore"), ("Dunmore", "Fenn"),
        ("Elder", "Dunmore"), ("Elder", "Fenn")]        # (who pays, who is paid)
SHARES = [("Corrie", "Elder")]
RANK = {"customer": 2, "peer": 1, "provider": 0}

class Net:
    def __init__(self, pays=PAYS, shares=SHARES, leaker=None, register=None, checkers=()):
        self.role = {}                                  # role[me, other]: what the other one is for me
        for customer, provider in pays:
            self.role[provider, customer], self.role[customer, provider] = "customer", "provider"
        for a, b in shares:
            self.role[a, b] = self.role[b, a] = "peer"
        self.names = sorted({a for a, _ in self.role})
        self.near = {v: [b for a, b in sorted(self.role) if a == v] for v in self.names}
        self.heard = {v: {} for v in self.names}        # heard[me][neighbor] = the way they told me
        self.told, self.owners, self.mail = {}, set(), deque()
        self.leaker, self.register, self.checkers = leaker, register, checkers

    def best(self, me):                                 # (neighbor, way), or None
        if me in self.owners:
            return None, ()
        order = lambda offer: (-RANK[self.role[me, offer[0]]], len(offer[1]), offer[0])
        return min(self.heard[me].items(), key=order, default=None)

    def may_tell(self, me, learned_from, to):           # one of the two has to pay me
        return (learned_from is None or self.role[me, learned_from] == "customer"
                or self.role[me, to] == "customer" or me == self.leaker)

    def tell(self, me):                                 # whoever has to know hears what's new
        choice = self.best(me)
        for to in self.near[me]:
            say = choice is not None and to != choice[0] and self.may_tell(me, choice[0], to)
            way = (me,) + choice[1] if say else None
            if way != self.told.get((me, to)):
                self.told[me, to] = way
                self.send(me, to, way)

    def send(self, me, to, way):
        self.mail.append((me, to, way))

    def receive(self, me, to, way):                     # way None: it doesn't exist any more
        false = way and to in self.checkers and way[-1] not in self.register
        before = self.best(to)
        if way is None or to in way or false:
            self.heard[to].pop(me, None)
        else:
            self.heard[to][me] = way
        if self.best(to) != before:
            self.tell(to)

    def claim(self, owner):
        self.owners.add(owner)
        self.tell(owner)
        while self.mail:
            self.receive(*self.mail.popleft())
        return self

def show(net, title):
    print(title)
    for me in net.names:
        neighbor, way = net.best(me)
        print(f"  {me:8} {', '.join((me,) + way):36} {net.role.get((me, neighbor), 'its own')}")

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["leak"]):
        sys.exit("Say nothing, or: leak")
    if sys.argv[1:]:
        show(Net().claim("Fenn"), "The way to Fenn, everybody keeps the rule")
        show(Net(leaker="Elder").claim("Fenn"), "The way to Fenn, Elder tells everything to everybody")
    else:
        net = Net().claim("Arden")
        show(net, "The way to Salt Bay (Arden)")
        print("Dunmore had heard:")
        for neighbor, way in net.heard["Dunmore"].items():
            print(f"  from {neighbor}, {net.role['Dunmore', neighbor]}: {', '.join(way)}")
