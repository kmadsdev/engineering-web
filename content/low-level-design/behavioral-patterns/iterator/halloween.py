# Ten percent more for everybody below 25,000, found by walking along an index on the salary.
# Run: python3 halloween.py
from bisect import bisect_right, insort

STAFF = {"Ann": 12000, "Bob": 17500, "Cid": 20000, "Dee": 24000, "Eva": 26000}
LIMIT = 25000


def by_salary(index):
    """Walk up the index. The place is the last (salary, name)."""
    place = 0
    while place < len(index) and index[place][0] < LIMIT:
        last = index[place]
        yield last
        place = bisect_right(index, last)


def raise_all(photo_first):
    index = sorted((salary, name) for name, salary in STAFF.items())
    raises = dict.fromkeys(STAFF, 0)
    walk = by_salary(index)
    for salary, name in list(walk) if photo_first else walk:
        index.remove((salary, name))
        insort(index, (salary * 110 // 100, name))      # whole dollars, rounded down
        raises[name] += 1
    return {name: (salary, raises[name]) for salary, name in index}


for photo_first in (False, True):
    after = raise_all(photo_first)
    print("find all first, then raise:" if photo_first else "raise while walking:")
    for name in STAFF:
        salary, times = after[name]
        print(f"   {name}  {STAFF[name]:6,} -> {salary:6,}   raises: {times}")
