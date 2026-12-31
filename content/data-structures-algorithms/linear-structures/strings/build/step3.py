# A text in 16 bytes: length, the first four letters, and the rest or its place. Run: python3 step3.py
import struct
from step1 import Text


class Column:
    """Many texts. Each has a record of 16 bytes, long ones also lie in the heap."""
    def __init__(self):
        self.records, self.heap, self.visits = [], Text(), 0

    def pack(self, data):
        if len(data) <= 12:
            return struct.pack("<I12s", len(data), data)           # 12s fills up with zero bytes
        place = self.heap.used
        self.heap.add(data)
        return struct.pack("<I4sQ", len(data), data[:4], place)

    def add(self, text):
        self.records.append(self.pack(text.encode()))

    def same(self, a, b):
        if a[:8] != b[:8]:                                         # length and prefix at once
            return False
        if a[8:] == b[8:]:
            return True
        length = struct.unpack_from("<I", a)[0]
        if length <= 12:
            return False
        self.visits += 1                                           # only now to the heap
        x, y = struct.unpack_from("<Q", a, 8)[0], struct.unpack_from("<Q", b, 8)[0]
        return self.heap.slots[x:x + length] == self.heap.slots[y:y + length]

    def find(self, text):
        used = self.heap.used
        wanted, self.visits = self.pack(text.encode()), 0
        rows = [i for i, r in enumerate(self.records) if self.same(r, wanted)]
        self.heap.used = used                                      # the wanted text doesn't stay in the column
        return rows, self.visits


if __name__ == "__main__":
    lines = ["Zo\u00eb & Finn", "Mia & Tom", "Zo\u00eb & Finn, June 12", "Mia & Tom, August 1", "Zo\u00eb & Finn, June 21"]
    column = Column()
    for line in lines:
        column.add(line)
    for line, record in zip(lines, column.records):
        print("%-20s %s" % (line, record.hex(" ", 4)))
    for wanted in ("Mia & Tom", "Zo\u00eb & Finn, June 12", "Ida & Max, March 30"):
        print("%-20s found in rows %s, visits to the heap: %d" % ((wanted,) + column.find(wanted)))
    empty = Column(); empty.add("")
    assert empty.find("") == ([0], 0) and column.find("Mia") == ([], 0) and column.heap.used == 59
