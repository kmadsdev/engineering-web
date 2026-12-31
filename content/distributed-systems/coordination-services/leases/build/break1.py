# break1.py: the giver sends an end ("until 12:00:10") instead of a length
from step2 import Clock

giver_wall, s1_wall = Clock(start=43_200), Clock(start=43_200 - 120)   # S1's date is 2 minutes behind
end = giver_wall.read(0) + 10                                          # 12:00:10
stops, free = s1_wall.real(end), giver_wall.real(end)
print(f"giver free after {free:.0f} s, S1 goes on for {stops:.0f} s: two holders for {stops - free:.0f} s")
