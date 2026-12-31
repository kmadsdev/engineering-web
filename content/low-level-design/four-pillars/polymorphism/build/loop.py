# One loop, three kinds of pens. Each kind answers the word "area" in its own way.
import math, sys

class Circle:
    def __init__(self, radius): self.radius = radius
    def area(self): return math.pi * self.radius ** 2

class Rect:
    def __init__(self, a, b): self.a, self.b = a, b
    def area(self): return self.a * self.b

class Triangle:
    def __init__(self, a, b): self.a, self.b = a, b
    def area(self): return self.a * self.b / 2

def total(pens):
    square_meters = 0
    for pen in pens:
        square_meters += pen.area()          # one line, three jobs
    return square_meters

kinds = {"C": Circle(3), "R": Rect(3, 4), "T": Triangle(30, 40)}
row = [kinds[letter] for letter in "CRRTCTRCCTRT"]
if __name__ == "__main__":
    if sys.argv[1:] == ["bench"]:
        class Bench: pass                    # somebody forgot the method
        row[8] = Bench()
    try: print(f"{len(row)} pens, {total(row):.1f} m2")
    except AttributeError as problem: print("stopped:", problem)
