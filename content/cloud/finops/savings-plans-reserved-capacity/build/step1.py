"""Step 1: thirty days of a canteen, sorted. How many rolls belong in the standing order?"""
LIST, ORDER = 1.00, 0.72             # dollars per roll: bought today, or promised for a year
WEEKEND = [100, 100, 105, 110, 115, 120, 125, 130]
WEEKDAYS = [200, 205, 210, 215, 220, 225, 230, 235, 240, 245, 250, 255, 260, 265, 270, 280, 290]
COURSES = [480, 500, 520, 540, 560]  # five days on which the nursing school comes, too
DAYS = WEEKEND + WEEKDAYS + COURSES


def best(sizes, rate):
    """The largest order whose last piece is still used in at least `rate` of all days."""
    row = sorted(sizes, reverse=True)
    for rank, size in enumerate(row, 1):
        if rank / len(row) >= rate:
            return size


if __name__ == "__main__":
    print("roll    eaten on    extra costs    order costs")
    for roll in (100, 200, 201, 300):
        days = sum(day >= roll for day in DAYS)
        print(f"{roll:4}  {days:2} of {len(DAYS)} days  {days * LIST:9.2f}  {len(DAYS) * ORDER:13.2f}")
    print(f"average day {sum(DAYS) / len(DAYS):.0f}, smallest day {min(DAYS)}, best order {best(DAYS, ORDER / LIST)}")
