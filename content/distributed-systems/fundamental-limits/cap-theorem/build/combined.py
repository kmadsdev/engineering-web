# Exercise 3: a majority that also respects the seat Tadeo holds.
from step2 import SEATS, SOLD, cut
from step3 import THREE

HELD = {"Tadeo": 1}                             # Maren and Signe hold none, they're the majority


def combined(office, hears, offices):
    mine = sum(1 for ticket in office.tickets if ticket[1] == office.name)
    if hears == offices:
        return True
    if hears > offices / 2:                     # leave alone what the silent ones hold
        return office.free() > sum(n for name, n in HELD.items() if name != office.name)
    return mine < HELD.get(office.name, 0)


offices, refused = cut(combined, THREE)
tickets = sorted(set().union(*(o.tickets for o in offices.values())))
print(f"{SOLD + len(tickets)} sold: {', '.join(t[2] for t in tickets)}")
print(f"sent away: {', '.join(refused)}")
assert SOLD + len(tickets) == SEATS and refused == ["a cyclist", "a nurse"]
