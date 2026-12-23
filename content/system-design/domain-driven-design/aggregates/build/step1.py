# Step 1: a root that guards its lines
class OverBudget(Exception): pass

class Order:                                    # the root: the only door to the lines
    def __init__(self, number, budget, lines=()):
        self.number, self.budget, self._lines = number, budget, list(lines)

    @property
    def total(self):
        return sum(price for name, price in self._lines)

    def add_line(self, name, price):            # the hatch: the rule is checked here and nowhere else
        if self.total + price > self.budget:
            raise OverBudget(f"{self.total} + {price} = {self.total + price}, more than {self.budget}")
        self._lines.append((name, price))

CLUB = [("shoes", 300)] * 5                     # five lines of $300, like five children of 30 kg

if __name__ == "__main__":
    order = Order(8414126, 2000, CLUB)
    print("start:", order.total)
    for who, name in (("Mia", "jerseys"), ("Jon", "balls")):
        try:
            order.add_line(name, 400)
            print(f"{who} adds {name} for 400: total {order.total}")
        except OverBudget as why:
            print(f"{who} adds {name} for 400: refused, {why}")
