# Two programs, one order in the state "packed": every order in which their steps can happen.
# Run: python3 orders.py
from itertools import combinations

def programs(how):
    """The steps of 'cancel' and 'hand_over'. Each step gets the order o and the program's own memory m."""
    def one(target, deed):
        def look(o, m):  m["seen"] = o["state"]
        def act(o, m):
            if m["seen"] == "packed": o["deeds"].append(deed)
        def write(o, m):
            if m["seen"] == "packed": o["state"] = target
        def move(o, m):                              # UPDATE ... WHERE state = 'packed': look and write in one step
            m["seen"] = o["state"]
            if o["state"] == "packed": o["state"] = target
        return {"look, act, write": [look, act, write], "look, write, act": [look, write, act], "move, act": [move, act]}[how]
    return one("canceled", "refund"), one("shipped", "parcel")

def play(how, places):
    """places: at which positions of the common row the first program has its steps."""
    a, b = programs(how)
    o, mem, steps = {"state": "packed", "deeds": []}, ({}, {}), (iter(a), iter(b))
    for i in range(len(a) + len(b)):
        who = 0 if i in places else 1
        next(steps[who])(o, mem[who])
    return o

# worked out by hand in the text: orders, and orders in which both deeds happen
for how, want in (("look, act, write", (20, 18)), ("look, write, act", (20, 12)), ("move, act", (6, 0))):
    n = len(how.split(", "))
    ends = [play(how, set(c)) for c in combinations(range(2 * n), n)]
    both = sum(len(o["deeds"]) == 2 for o in ends)
    assert (len(ends), both) == want and all(o["deeds"] for o in ends)
    print(f"{how:18}{len(ends):3} orders, refund AND parcel in {both}")
