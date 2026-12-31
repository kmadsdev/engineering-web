# Step 3: the store remembers the highest number, and refuses everything below it.
# Run: python3 step3.py
from step2 import Store, main


class CheckingStore(Store):
    def __init__(self):
        super().__init__()
        self.highest = {}                           # name of the file -> highest number so far

    def show(self, name, number):
        if type(number) is not int or number < self.highest.get(name, 0):
            return False
        self.highest[name] = number                 # compare and remember in one go
        return True

    def write(self, name, body, number):
        if not self.show(name, number):
            return f"REFUSED, {self.highest.get(name, 0)} was here"
        return super().write(name, body, number)


if __name__ == "__main__":
    main(__file__, CheckingStore())
