from step1 import SIZE, load, memory, store

free_blocks = {}                             # size in places: addresses of blocks that were given back
next_free = 256

def allocate(places):
    global next_free
    if free_blocks.get(places):
        return free_blocks[places].pop()
    if next_free + SIZE * places > len(memory):
        raise MemoryError("the building is full")
    address, next_free = next_free, next_free + SIZE * places
    return address

def release(address, places):
    free_blocks.setdefault(places, []).append(address)

class Array:
    def __init__(self):
        self.block, self.length, self.capacity = 0, 0, 0
        self.copied = 0                      # only for our curiosity

    def place(self, seat):
        if not 0 <= seat < self.length:
            raise IndexError(f"seat {seat} of {self.length}")
        return self.block + SIZE * seat

    def get(self, seat):
        return load(self.place(seat))

    def set(self, seat, value):
        store(self.place(seat), value)

    def grow(self, capacity):
        new = allocate(capacity)
        for seat in range(self.length):
            store(new + SIZE * seat, load(self.block + SIZE * seat))
        self.copied += self.length
        if self.capacity:
            release(self.block, self.capacity)
        self.block, self.capacity = new, capacity

    def append(self, value):
        if self.length == self.capacity:
            self.grow(max(1, 2 * self.capacity))
        store(self.block + SIZE * self.length, value)
        self.length += 1

if __name__ == "__main__":
    choir = Array()
    for number in range(17):
        before = choir.capacity
        choir.append(100 + number)
        if choir.capacity != before:
            print(f"append {number + 1:2}: {choir.capacity:2} places at address {choir.block}, {choir.copied:2} copied so far")
    print("seat 12:", choir.get(12))
    try:
        choir.get(17)
    except IndexError as error:
        print("refused:", error)
