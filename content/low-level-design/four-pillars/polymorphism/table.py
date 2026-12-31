# Choosing by a table that the program fills itself: python3 table.py, or with a word: unknown, twice
import math, sys

AREAS = {}                                   # the name of a kind -> what to do

def kind(name):
    def enter(function):
        if name in AREAS: raise ValueError(f"{name} already has an entry: {AREAS[name].__name__}")
        AREAS[name] = function
        return function
    return enter

@kind("circle")
def circle_area(pen): return math.pi * pen["radius"] ** 2

@kind("rect")
def rect_area(pen): return pen["a"] * pen["b"]

def area(pen):
    try: rule = AREAS[pen["kind"]]
    except KeyError: raise ValueError(f"no rule for {pen.get('kind')!r}, I know {', '.join(sorted(AREAS))}") from None
    return rule(pen)

if __name__ == "__main__":
    order = [{"kind": "circle", "radius": 3}, {"kind": "rect", "a": 3, "b": 4}]      # as it came out of a file
    if "unknown" in sys.argv: order.append({"kind": "hexagon", "side": 2})
    try:
        if "twice" in sys.argv:
            @kind("rect")
            def rect_area_in_feet(pen): return pen["a"] * pen["b"] * 10.764
        print(f"{sum(area(pen) for pen in order):.1f} m2")
    except ValueError as problem: print("refused:", problem)
