# The Sunday of the page, minute by minute, with each of the four rules. Run: python3 sunday.py
from step2 import RULES, RulePlate

def sunday(rule, until=40, room=5):
    """One pancake a minute. Up to minute 10 each is eaten at once, then one every two minutes."""
    plate, pan, made, refused_at, meals = RulePlate(room, rule), None, 0, None, []
    for minute in range(1, until + 1):
        if minute > 10 and minute % 2 == 0 and plate.row:
            meals.append((plate.take(), minute))
        if pan is None:                         # a cook who waits makes no new one
            made += 1
            pan = made
        if len(plate.row) == room:
            refused_at = refused_at or (minute, pan)
            if rule == "wait":
                continue                        # he stands there with the pan
        plate.put(pan, dear=pan % 3 == 0)       # every third one has blueberries
        pan = None
        if minute <= 10:
            meals.append((plate.take(), minute))
        assert plate.offered == plate.eaten + len(plate.dog) + len(plate.row)
    return plate, made, refused_at, meals

if __name__ == "__main__":
    print("rule    made  eaten  dog  with blueberries  the dog's first ones  still on the plate")
    for rule in RULES:
        plate, made, _, _ = sunday(rule)
        blue = sum(n % 3 == 0 for n in plate.dog)
        first = " ".join(map(str, plate.dog[:4])) or "-"
        print(f"{rule:6}  {made:4}  {plate.eaten:5}  {len(plate.dog):3}  {blue:16}  {first:20}  {' '.join(map(str, plate.row))}")
    minute, number = sunday("newest")[2]
    print(f"a plate for 5 is full for number {number}, in minute {minute}")
    plate, made, (minute, number), meals = sunday("newest", until=90, room=20)
    age = max(eaten - n for n, eaten in meals)
    print(f"a plate for 20 is full for number {number}, in minute {minute}, and the oldest one eaten is {age} minutes old")
