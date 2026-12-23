"""Break it: plan with the average, and forget a unit. Run: python3 break_it.py"""
from units import Q

arriving = {18: 300, 19: 500, 20: 700, 21: 3000, 22: 500}
for grills in (4, 10, 12):
    line, longest = 0, 0
    for hour, people in arriving.items():
        line = max(0, line + people - grills * 300)    # nobody goes home hungry before 23:00
        longest = max(longest, line)
        if grills == 4:
            print(f"  {hour + 1}:00  {people:>5,} came, {line:>5,} still in line")
    print(f"{grills} grills: longest line {longest:,}, without a sausage at 23:00: {line:,}")
assert sum(arriving.values()) == 5000

opens = 500e6                                          # per day? per hour? The number doesn't say
print(f"read per hour: {opens / 3600:,.0f}/s, so {opens * 24 / 50e6:.0f} opens per person and day")
dashboard = Q(500e6, open=1, day=-1)
print("with its unit: ", dashboard / Q(3600, second=1, hour=-1))
