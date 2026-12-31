# Exercise 3: whoever hasn't emptied the box for some weeks is crossed off the list. The publisher waits for room.
from step2 import show
from step4 import SmallBoxShop, play

class ForgettingShop(SmallBoxShop):
    def __init__(self, patience):
        super().__init__("wait")
        self.patience, self.idle, self.crossed = patience, {}, {}

    def collect(self, name):
        self.idle[name] = 0
        return super().collect(name)

    def week_ends(self):
        for name in list(self.boxes):
            self.idle[name] = self.idle.get(name, 0) + 1
            if self.idle[name] > self.patience:
                self.crossed[name] = self.collect(name)
                del self.boxes[name], self.idle[name]
                for people in self.wants.values():
                    if name in people:
                        people.remove(name)

for patience in (10, 6):
    shop, got, sent, parcels = play("wait", shop=ForgettingShop(patience))
    late = max(week - parcel[0] for parcel, week in sent.items())
    print(f"patience of {patience} weeks: the longest wait at the counter is {late} weeks")
    print("  Halloran finds       ", show(issue for issue, week in got["Halloran"]))
    print("  thrown out with a box", show(shop.crossed.get("Halloran", [])))
