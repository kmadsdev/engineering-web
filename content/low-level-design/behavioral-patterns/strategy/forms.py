# One rule in three forms, and what a function remembers. Run: python3 forms.py
class Evening:                                  # form 1: a class with one method, as in the book of 1994
    def __init__(self, percent):
        self.percent = percent
    def price(self, full):
        return full - full * self.percent // 100

def evening(percent):                           # form 2: a function that remembers its percent
    def price(full):
        return full - full * percent // 100
    return price

short = lambda full: full - full * 20 // 100    # form 3: no name, nothing to set

def pay(full, rule):                            # the calculator needs only "something to call"
    return rule(full)

print("three forms: ", pay(10200, Evening(20).price), pay(10200, evening(20)), pay(10200, short))

late = [lambda full: full - full * percent // 100 for percent in (10, 20, 30)]
now = [evening(percent) for percent in (10, 20, 30)]
print("one variable:", [rule(10000) for rule in late])
print("one each:    ", [rule(10000) for rule in now])
assert [rule(10000) for rule in now] == [9000, 8000, 7000]
