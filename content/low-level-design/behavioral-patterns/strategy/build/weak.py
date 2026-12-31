# Break it: the check from step 3, with values that hide the fault of a - b.
from step3 import check, minus

print("0 and two billion:  ", check(minus, [0, 2_000_000_000]))
print("and minus two billion:", check(minus, [-2_000_000_000, 0, 2_000_000_000]))
