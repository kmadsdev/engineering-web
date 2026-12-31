# Step 1: a ring of places, for one person alone.
class Ring:
    def __init__(self, places):
        self.slots, self.head, self.count = [None] * places, 0, 0     # head: where the oldest item lies

    def put(self, item):
        assert self.count < len(self.slots), "full"
        self.slots[(self.head + self.count) % len(self.slots)] = item
        self.count += 1

    def take(self):
        assert self.count > 0, "empty"
        item, self.slots[self.head] = self.slots[self.head], None     # the place forgets the item
        self.head = (self.head + 1) % len(self.slots)
        self.count -= 1
        return item

if __name__ == "__main__":
    ring = Ring(3)
    for order in "put A, put B, take, put C, put D, take, take, take".split(", "):
        got = ring.put(order[-1]) if order != "take" else ring.take()
        print(f"{order:6} {got or '':2} slots {ring.slots}  head {ring.head}  count {ring.count}")
