# Break it: three ways to get an end wrong.
from step2 import Yard
from step3 import Order, Shallow

def twice(yard):                               # two owners, two ends
    first = Shallow(yard, 1007)
    first.add("kettle", 4200, 1)
    second = first.copy(1008)
    first.destroy()
    second.destroy()

def late(yard):                                # somebody kept the number of a part
    order = Order(yard, 1007)
    order.add("kettle", 4200, 1)
    kept = order.lines[0]
    order.destroy()
    yard.read(kept)

def never(yard):                               # the order goes without its parts
    order = Order(yard, 1007)
    order.add("kettle", 4200, 1)

for way in (twice, late, never):
    yard = Yard()
    try:
        way(yard)
        said = "no error"
    except LookupError as error:
        said = f"LookupError: {error}"
    print(f"{way.__name__:6} {said}. Still in the yard: {yard.parts}, freed: {yard.freed}")
