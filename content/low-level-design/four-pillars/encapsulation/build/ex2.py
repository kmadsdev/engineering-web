# Exercise 2: one bed. No two visits may overlap, and no single visit can know that.
from step5 import parse

class Calendar:
    def __init__(self):
        self.__visits = {}

    def book(self, name, visit):
        for other, taken in self.__visits.items():
            if other != name and visit.start <= taken.end and taken.start <= visit.end:
                raise ValueError(f"{visit.start}-{visit.end}: {other} is here {taken.start}-{taken.end}")
        self.__visits[name] = visit         # a new wish of the same person replaces the old one

    def visits(self):
        return dict(self.__visits)          # a copy, and the ranges in it can't be changed

march = Calendar()
for name, text in [("Elsbeth", "10-14"), ("Elsbeth", "6-8"), ("Fleur", "7-9"), ("Fleur", "20-22"), ("Joris", "22-24")]:
    try:
        march.book(name, parse(text))
        print(f"{name:8} {text:6} booked")
    except ValueError as refusal:
        print(f"{name:8} {text:6} refused, {refusal}")
march.visits().clear()
print("after a stranger's clear():", ", ".join(march.visits()))
assert list(march.visits()) == ["Elsbeth", "Fleur"]
