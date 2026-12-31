# Exercise 3: three children put jam on, and the pancakes come back in their old order.
class Sorter:
    """Holds back whatever comes too early. A gap has to be reported, or everything behind it waits for good."""
    def __init__(self):
        self.next, self.early = 1, {}

    def arrive(self, number, item):             # item None: this one was dropped
        if number < self.next or number in self.early:
            raise ValueError(f"number {number} came twice")
        self.early[number] = item
        ready = []
        while self.next in self.early:
            item = self.early.pop(self.next)
            self.next += 1
            if item is not None:
                ready.append(item)
        return ready

sorter = Sorter()
for number, item in [(2, "p2"), (3, "p3"), (1, "p1"), (5, "p5"), (6, "p6"), (4, None)]:
    ready = sorter.arrive(number, item)
    print(f"in: {number} {'dropped' if item is None else '       '}  out: {' '.join(ready) or '-':9}  held back: {sorted(sorter.early)}")
