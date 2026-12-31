# Step 3: three ways to a second order. Only two of them keep one owner per part.
from step2 import Order, Yard

class Order(Order):
    def copy(self, number):                    # deep: new parts with the same values
        other = type(self)(self.yard, number)
        for part in self.lines:
            other.add(*self.yard.read(part))
        return other

    def move(self, number):                    # the parts get another owner, the old one lets go
        other = type(self)(self.yard, number)
        other.lines, self.lines = self.lines, []
        return other

    def change(self, place, quantity):
        self.yard.read(self.lines[place])[2] = quantity

class Shallow(Order):
    def copy(self, number):                    # wrong: the numbers of the same parts
        other = type(self)(self.yard, number)
        other.lines = list(self.lines)
        return other

if __name__ == "__main__":
    for kind in (Order, Shallow):
        yard = Yard()
        first = kind(yard, 1007)
        first.add("kettle", 4200, 1)
        second = first.copy(1008)
        second.change(0, 2)
        print(f"{kind.__name__:8} parts {first.lines} and {second.lines}, totals {first.total()} and {second.total()}")
        try:
            second.destroy()
            first.destroy()
            print(f"{'':8} freed: {yard.freed}")
        except LookupError as error:
            print(f"{'':8} {error}")
    moved = first = Order(Yard(), 1007)
    first.add("kettle", 4200, 1)
    moved = first.move(1007)
    print("move     parts", first.lines, "and", moved.lines)
