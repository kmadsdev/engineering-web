# Exercise 3: the machine of cobalt is replaced. Does the new one keep the name?
from step1 import FIVE
from step2 import moved
from step3 import PointRing, MANY

before = PointRing(FIVE)
had = sum(before.owner(k) == "cobalt" for k in MANY)
for name in ("cobalt", "10.0.1.9"):
    after = PointRing([name if s == "cobalt" else s for s in FIVE])
    gone = moved(MANY, before, after)
    print(f"new machine called {name}: {len(gone):,} of 100,000 farms change their server")
print(f"cobalt had {had:,}")
