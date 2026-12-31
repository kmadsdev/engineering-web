# Step 2: now the parts lie in a yard that counts. Each part is taken once and has to be freed once.
class Yard:
    def __init__(self):
        self.parts, self.freed = {}, []        # what lies here now, and how often each number was freed

    def take(self, values):
        self.freed.append(0)
        self.parts[len(self.freed)] = list(values)
        return len(self.freed)                 # the number of the new part

    def read(self, number):
        if number not in self.parts:
            raise LookupError(f"part {number} is gone")
        return self.parts[number]

    def free(self, number):
        self.freed[number - 1] += 1
        if number not in self.parts:
            raise LookupError(f"part {number} was freed twice")
        del self.parts[number]

class Order:
    def __init__(self, yard, number):
        self.yard, self.number, self.lines = yard, number, []        # lines: numbers of parts

    def add(self, product, cents, quantity):
        self.lines.append(self.yard.take([product, cents, quantity]))

    def remove(self, place):
        self.yard.free(self.lines.pop(place))

    def total(self):
        return sum(cents * quantity for _, cents, quantity in map(self.yard.read, self.lines))

    def destroy(self):
        while self.lines:                      # the last one first
            self.yard.free(self.lines.pop())

if __name__ == "__main__":
    yard = Yard()
    order = Order(yard, 1007)
    order.add("kettle", 4200, 1)
    order.add("blanket", 2500, 2)
    order.remove(1)
    print("in the yard:", yard.parts, "| freed:", yard.freed)
    order.destroy()
    print("in the yard:", yard.parts, "| freed:", yard.freed)
