# step3.py: values can leave, and an empty array gives room back
import sys
from step1 import Array


class ShrinkingArray(Array):
    def __init__(self, rule):
        super().__init__()
        self.share = {"half": 2, "quarter": 4}[rule]    # shrink at 1/2 or at 1/4

    def pop(self):
        if self.size == 0:
            raise IndexError("pop from an empty array")
        self.size -= 1
        value = self.buffer[self.size]
        self.buffer[self.size] = None
        self.stores += 1
        if len(self.buffer) > 1 and self.size * self.share <= len(self.buffer):
            self.move(len(self.buffer) // 2)
        return value


if __name__ == "__main__":
    rule = sys.argv[1] if len(sys.argv) > 1 else "quarter"
    if rule not in ("half", "quarter"):
        sys.exit("Shrink at which share? Say half or quarter.")
    array = ShrinkingArray(rule)
    for n in range(512):
        array.append(n)
    print("512 appends:", array.stores, "stores")
    before = array.stores
    for _ in range(500):                        # the uncle: one stamp more, one stamp less
        array.append("the 513th")
        array.pop()
    row = array.stores - before
    print("500 times append and pop at the border:", row, "stores,", row / 1000, "per operation")
