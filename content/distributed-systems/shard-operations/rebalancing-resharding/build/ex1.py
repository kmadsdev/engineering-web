# Exercise 1: an account is closed while its slot is copied. Run: python3 ex1.py
def move(deletes_travel):
    old, log = {"account:7": 40000, "account:27": 12500}, []
    place, snapshot = len(log), dict(old)               # the box for the slips, then the copy
    del old["account:27"]; log.append(("account:27", None))         # None says: this row is gone
    old["account:7"] = 39000; log.append(("account:7", 39000))
    new = snapshot
    for key, value in log[place:]:
        if value is not None: new[key] = value
        elif deletes_travel: new.pop(key, None)
    return old, new

for travel in (False, True):
    old, new = move(travel)
    print(f"deletions travel: {travel!s:5}  shard 3 {sorted(old)}, shard 19 {sorted(new)}")
assert old == new
