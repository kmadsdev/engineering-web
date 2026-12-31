# Step 4: count what's put into a bag, as a child and with a bag inside.
class Bag:                                  # somebody else's library, version 1
    def __init__(self): self.items = []
    def add(self, x): self.items.append(x)
    def add_all(self, xs):
        for x in xs: self.add(x)            # calls its own add

class Bag2(Bag):                            # stands for version 2 of the same library
    def add_all(self, xs): self.items.extend(xs)    # faster, and no add any more

def children_of(Parent):
    class CountsBoth(Parent):
        count = 0
        def add(self, x): self.count += 1; super().add(x)
        def add_all(self, xs): xs = list(xs); self.count += len(xs); super().add_all(xs)

    class CountsAdd(Parent):
        count = 0
        def add(self, x): self.count += 1; super().add(x)

    return CountsBoth(), CountsAdd()

class Holder:                               # has a bag, isn't one
    def __init__(self, bag): self.bag, self.count = bag, 0
    def add(self, x): self.count += 1; self.bag.add(x)
    def add_all(self, xs): xs = list(xs); self.count += len(xs); self.bag.add_all(xs)

def table():
    rows = []
    for version, Parent in ((1, Bag), (2, Bag2)):
        counters = [*children_of(Parent), Holder(Parent())]
        for counter in counters: counter.add_all(["head", "body", "legs"])
        rows.append((version, *(counter.count for counter in counters)))
    return rows

if __name__ == "__main__":
    print("three strips go in     child, both  child, add only  bag inside")
    for version, both, only, holder in table():
        print(f"library version {version} {both:16} {only:16} {holder:11}")
    assert table() == [(1, 6, 3, 3), (2, 3, 0, 3)]
