# Step 2: the rule for a full plate becomes a setting, and whatever falls is counted.
from step1 import Plate

RULES = ("wait", "newest", "oldest", "thin")

class RulePlate(Plate):
    def __init__(self, room, rule, mark=4):
        if rule not in RULES:
            raise ValueError(f"unknown rule {rule!r}, choose one of {RULES}")
        super().__init__(room)
        self.rule, self.mark = rule, mark
        self.offered = self.eaten = 0
        self.dog = []                           # everything that fell, in order

    def put(self, item, dear=False):
        with self.lock:
            while self.rule == "wait" and len(self.row) == self.room:
                self.space.wait()
            self.place(item, dear)

    def place(self, item, dear):                # whoever calls this holds the lock
        self.offered += 1
        full = len(self.row) == self.room
        if full and self.rule == "oldest":
            self.dog.append(self.row.popleft())
        elif full or (self.rule == "thin" and not dear and len(self.row) >= self.mark):
            self.dog.append(item)
            return
        self.row.append(item)
        self.goods.notify()

    def take(self):
        with self.lock:
            while not self.row:
                self.goods.wait()
            self.eaten += 1
            self.space.notify()
            return self.row.popleft()

if __name__ == "__main__":
    for rule in RULES[1:]:
        plate = RulePlate(5, rule)
        for n in range(1, 8):                   # seven pancakes, nobody eats
            plate.put(n, dear=n % 3 == 0)       # every third one has blueberries
        assert plate.offered == plate.eaten + len(plate.dog) + len(plate.row) == 7
        print(f"{rule:6}  on the plate: {list(plate.row)}   for the dog: {plate.dog}")
