# Step 1: an order that owns its lines. Nobody else ever holds one.
class Order:
    def __init__(self, number, customer):
        self.number = number
        self.customer = customer               # somebody else's: only the name
        self._lines = []                       # parts: made here, changed here

    def add(self, product, cents, quantity):
        if cents < 0 or quantity < 1:
            raise ValueError("a line needs a price and at least one piece")
        self._lines.append([product, cents, quantity])

    def lines(self):
        return [tuple(line) for line in self._lines]        # copies for the visitor

    def total(self):
        return sum(cents * quantity for _, cents, quantity in self._lines)

if __name__ == "__main__":
    order = Order(1007, "Marit")
    order.add("kettle", 4200, 1)
    order.add("blanket", 2500, 2)
    order.add("firewood", 800, 3)
    print("total", order.total())
    order.lines().clear()                      # the visitor's own list, not the order's
    print("after a visitor emptied his list:", len(order.lines()), "lines, total", order.total())
