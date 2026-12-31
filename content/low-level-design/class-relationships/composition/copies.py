# Python's own copies and one of ours: python3 copies.py copy, escape or back
import copy, gc, sys, weakref

class Customer:
    def __init__(self, name): self.name = name

class Line:
    def __init__(self, product, cents, quantity): self.product, self.cents, self.quantity = product, cents, quantity

class Order:
    def __init__(self, number, customer, lines): self.number, self.customer, self.lines = number, customer, lines
    def reorder(self, number):
        return Order(number, self.customer, [Line(l.product, l.cents, l.quantity) for l in self.lines])

class Child:
    """A line that knows its order, with a strong or a weak reference."""
    def __init__(self, order, weak): self.order = weakref.ref(order) if weak else order

def shared(a, b): return "shared" if a is b else "its own"

what = sys.argv[1] if len(sys.argv) == 2 else ""
if what == "copy":
    first = Order(1007, Customer("Marit"), [Line("kettle", 4200, 1), Line("blanket", 2500, 2)])
    print(f"{'':20}{'list':10}{'line 1':10}customer")
    for name, second in (("copy.copy", copy.copy(first)), ("copy.deepcopy", copy.deepcopy(first)), ("reorder", first.reorder(1008))):
        print(f"{name:20}{shared(first.lines, second.lines):10}{shared(first.lines[0], second.lines[0]):10}{shared(first.customer, second.customer)}")
elif what == "escape":
    order = Order(1007, Customer("Marit"), [Line("kettle", 4200, 1), Line("blanket", 2500, 2)])
    order.total = 9200                                 # kept up to date by the order's own methods
    visitor = order.lines                              # and here the list itself gets out
    visitor.append(Line("firewood", 800, 3))
    print("the order says", order.total, "| its lines say", sum(l.cents * l.quantity for l in order.lines))
elif what == "back":
    gc.disable()                                       # only the counters work now
    for weak in (False, True):
        order = Order(1007, None, [])
        order.lines.append(Child(order, weak))
        watch = weakref.ref(order)
        del order
        after = "gone" if watch() is None else "still there"
        gc.collect()
        print(f"{'weak' if weak else 'strong':7} back reference: after del {after}, after the collector {'gone' if watch() is None else 'still there'}")
else:
    sys.exit("usage: python3 copies.py copy | escape | back")
