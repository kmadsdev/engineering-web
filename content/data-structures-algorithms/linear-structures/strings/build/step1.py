# A text that knows its length and its capacity. Run: python3 step1.py
class Text:
    def __init__(self, capacity=16):
        self.slots = bytearray(capacity)      # the rail: a fixed row of bytes
        self.used = 0                         # the slip: how many of them count
        self.moved = 0                        # only for us: old bytes put over

    def add(self, data):
        need = self.used + len(data)
        if need > len(self.slots):
            self.grow(need)
        self.slots[self.used:need] = data
        self.used = need

    def grow(self, need):
        capacity = max(len(self.slots), 1)
        while capacity < need:
            capacity *= 2
        longer = bytearray(capacity)
        longer[:self.used] = self.slots[:self.used]
        self.moved += self.used
        self.slots = longer

    def bytes(self):
        return bytes(self.slots[:self.used])


if __name__ == "__main__":
    line = Text()
    for word in ("Zo\u00eb", " & ", "Finn", ", June 12"):
        line.add(word.encode())
        print("%-10s used %2d of %2d, moved %2d" % (word, line.used, len(line.slots), line.moved))
    print(line.bytes().decode(), "|", line.slots.hex(" ", 4))
