import step2
from step1 import SIZE, load, store

class Array(step2.Array):
    def insert(self, seat, value):
        if not 0 <= seat <= self.length:
            raise IndexError(f"seat {seat} of {self.length}")
        self.append(value)                   # makes room, with a new block if necessary
        for right in range(self.length - 1, seat, -1):
            self.set(right, self.get(right - 1))
        self.set(seat, value)

    def remove(self, seat):
        value = self.get(seat)
        for left in range(seat, self.length - 1):
            self.set(left, self.get(left + 1))
        self.length -= 1
        return value

    def swap_remove(self, seat):
        value = self.get(seat)
        self.set(seat, self.get(self.length - 1))
        self.length -= 1
        return value

    def values(self):
        return [self.get(seat) for seat in range(self.length)]

if __name__ == "__main__":
    choir = Array()
    for number in range(6):
        choir.append(100 + number)
    choir.insert(3, 7)
    print("insert(3, 7)   ", choir.values())
    print("remove(3)      ", choir.remove(3), choir.values())
    print("swap_remove(1) ", choir.swap_remove(1), choir.values())
