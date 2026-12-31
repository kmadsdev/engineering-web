# Break it: the publisher waits for room, and Mr. Halloran has moved away for good.
from step4 import play, show
shop, got, sent, parcels = play("wait", back=999, end=52)
print("a year later, still at the counter:", show(p[1:] for p in parcels))
for name in ("Kwame", "June", "Tove"):
    print(f"{name:5} got {show(issue for issue, week in got[name])}")
assert len(sent) == 3 and len(parcels) == 3
