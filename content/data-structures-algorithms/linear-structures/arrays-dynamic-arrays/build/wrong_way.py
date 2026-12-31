from step3 import Array

class FromTheLeft(Array):
    def insert(self, seat, value):
        self.append(value)
        for right in range(seat + 1, self.length):       # from the left: wrong
            self.set(right, self.get(right - 1))
        self.set(seat, value)

if __name__ == "__main__":
    for kind in (Array, FromTheLeft):
        choir = kind()
        for number in range(6):
            choir.append(100 + number)
        choir.insert(3, 7)
        print(f"{kind.__name__:12}", choir.values())
