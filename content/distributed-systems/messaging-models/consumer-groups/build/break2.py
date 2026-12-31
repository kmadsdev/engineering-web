# Break it, 2: house 40 of street 8 takes six minutes. Who reports no house for five is off the list.
from step1 import NAMES, divide
LIMIT, SLOW, HOUR = 5, 6, 60                                   # minutes. The way of the whistle, as in step 5
team, owner, number = list(NAMES), divide(NAMES, {}), 6
rings, back, standing = [(0, owner[8])], [], 0
for now in range(1, HOUR):
    start, child = rings[-1]
    back += [name for t, name in rings if t + SLOW == now]     # done. The note is refused, back to the kiosk
    if now == start + LIMIT:                                   # she's off the list, so the whistle can end
        team = [m for m in team if m != child] + back
        owner, number, back = divide(team, {s: m for s, m in owner.items() if m != child}), number + 1, []
        rings.append((now, owner[8]))
    elif back: standing += 1                                   # all wait for the one at house 40
for now, child in rings: print(f"{now:>3} min  {child} rings at house 40")
papers = sum(t + SLOW <= HOUR for t, _ in rings)
print(f"after an hour: list {number}, {papers} papers in one letterbox, nobody ever got to house 41,")
print(f"and for {standing} of 60 minutes everybody stood at the kiosk")
