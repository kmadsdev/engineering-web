# Exercise 3: how many keys change their partition when 12 become more?
from math import lcm
for new in (13, 16, 24, 36):
    whole = lcm(12, new)
    moved = sum(h % 12 != h % new for h in range(whole))
    assert moved == whole - 12
    print(f"12 to {new}: {moved} of {whole} remainders move = {moved / whole:.1%}")
