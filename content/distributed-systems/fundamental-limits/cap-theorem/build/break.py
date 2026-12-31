# Break it: "one seat alone" becomes "one seat alone per day". The cable stays down for a week.
from step2 import SEATS, SOLD

for days in range(1, 8):
    alone = {"Maren": 0, "Tadeo": 0}
    for day in range(days):
        for name in alone:
            if SOLD + alone[name] < SEATS:       # each looks at its own list only
                alone[name] += 1
    total = SOLD + sum(alone.values())
    print(f"after day {days}: {total} sold, {max(0, total - SEATS)} too many")
assert total == 43
