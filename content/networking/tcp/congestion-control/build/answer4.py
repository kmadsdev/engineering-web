# Answer 4: one download opens six connections, the other one opens one.
# Run: python3 answer4.py
from step3 import Cubic
from step5 import share, jain

speeds, _, _ = share([Cubic] * 7, 650)
six, one = sum(speeds[:6]), speeds[6]
print(f"six connections {six:.1f} Mbit/s, one connection {one:.1f}, so {six / (six + one):.0%} go to the first download")
print(f"Jain's index between the seven connections {jain(speeds):.2f}, between the two people {jain([six, one]):.2f}")
