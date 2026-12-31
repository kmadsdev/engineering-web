# Exercise 1: part of an order goes out early. Its lines move, none is copied and none gets lost.
from step2 import Yard
from step3 import Order

def split(order, places, number):
    if len(set(places)) != len(places) or not all(0 <= p < len(order.lines) for p in places):
        raise ValueError("each place once, and only places that exist")
    early = Order(order.yard, number)
    early.lines = [order.lines[p] for p in places]
    order.lines = [part for p, part in enumerate(order.lines) if p not in places]
    return early

yard = Yard()
order = Order(yard, 1007)
for line in (("kettle", 4200, 1), ("blanket", 2500, 2), ("firewood", 800, 3)):
    order.add(*line)
before = order.total()
early = split(order, [0, 2], 1009)
print("early", early.lines, early.total(), "| rest", order.lines, order.total(), "| sum", early.total() + order.total())
assert before == early.total() + order.total() == 11600
for wrong in ([0, 0], [5], [-1]):
    try:
        split(order, wrong, 1010)
    except ValueError as error:
        print(wrong, "refused:", error)
early.destroy()
order.destroy()
print("freed:", yard.freed)
