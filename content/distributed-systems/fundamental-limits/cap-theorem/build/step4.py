# Step 4: the cable is back, and two lists have to become one. Two ways.
from step2 import SEATS, SOLD, TWO, cut, go_on

offices, _ = cut(go_on, TWO)

# Way 1: each office kept only a number and the hour of its last change. The latest hour wins.
sheets = [(max(o.tickets)[0], SOLD + len(o.tickets), o.name) for o in offices.values()]
for hour, number, name in sheets:
    print(f"{name}'s sheet: {number} sold, last change at hour {hour}")
hour, number, name = max(sheets)
true = SOLD + sum(len(o.tickets) for o in offices.values())
print(f"latest wins: {number} sold, from {name}. No error. In truth {true} tickets are out, so {true - number} are lost\n")
assert (number, true) == (40, 42)

# Way 2: each office kept every ticket. Put them together, first come first served.
tickets = sorted(set().union(*(o.tickets for o in offices.values())))
for place, (hour, name, customer) in enumerate(tickets, SOLD + 1):
    print(f"ticket {place}: hour {hour:2}, {name}, {customer}{'' if place <= SEATS else ': Monday, and a voucher'}")
assert [t[2] for t in tickets[SEATS - SOLD:]] == ["a cyclist", "a nurse"]
