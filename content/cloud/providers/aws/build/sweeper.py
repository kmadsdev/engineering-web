"""Exercise 4: every machine gets an end when it's launched, and a sweeper looks once an hour.
Run: python3 sweeper.py"""
PRICE = 0.192

def owed(end, looks_at, back_at):
    """Hours billed for one machine started at 18:00 and forgotten until back_at."""
    if end is None: return back_at - 18
    first_look = next(h for h in looks_at if h >= end)
    return min(first_look, back_at) - 18

hourly = [h + 0.5 for h in range(18, 100)]                # the sweeper looks at half past
for name, end in [("no end", None), ("end at 23:00", 23), ("end at midnight", 24)]:
    hours = owed(end, hourly, 71)
    print(f"{name:16} {hours:5.1f} h each, six machines ${6 * hours * PRICE:6.2f}")
assert owed(23, hourly, 71) == 5.5
