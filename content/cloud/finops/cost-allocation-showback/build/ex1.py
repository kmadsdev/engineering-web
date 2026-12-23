# What does one more night of the load test cost the team that decides about it?
from step2 import *
NIGHT = 1000
print("own meter, checkout pays:", NIGHT / 100)
for name, key in (("heads", HEADS), ("weeks", WEEKS)):
    print(f"in the pot by {name}, checkout pays: {split(NIGHT, key)['checkout'] / 100}")
