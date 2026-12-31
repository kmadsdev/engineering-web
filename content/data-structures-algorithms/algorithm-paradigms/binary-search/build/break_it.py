# The second night: the cake is away for a while and comes back. python3 break_it.py 40: for 40 pictures
import sys
from step1 import first_yes

given = sys.argv[1] if len(sys.argv) > 1 else "20"
if given not in map(str, range(11, 130)): sys.exit("Give the length of the repair: 11 to 129 pictures")
AWAY = int(given)

def strip(repair, gone_for_good=380):
    return [None] + [p in repair or p >= gone_for_good for p in range(1, 481)]

night, looks = strip(range(230, 230 + AWAY)), []
answer = first_yes(0, 480, lambda p: looks.append(p) or night[p])
print("looks", *looks)
print("the search says", answer, "| gone for good since 380")
assert night[answer] and not night[answer - 1]          # it did find a change, only not the wanted one

starts = range(1, 380 - AWAY)                           # every place at which the cake comes back before 380
wrong = sum(first_yes(0, 480, strip(range(s, s + AWAY)).__getitem__) != 380 for s in starts)
print(f"a repair of {AWAY} pictures, at each of {len(starts)} places: {wrong} wrong answers, {wrong / len(starts):.0%}")

def careful(strip, step=20):                            # one look every 20 pictures, from the end
    p = 480
    while p > 0 and strip[p]:
        p -= step
    return first_yes(p, p + step, strip.__getitem__)
right = [s for s in starts if careful(strip(range(s, s + AWAY))) == 380]
print(f"a look every 20 pictures from the end, then halving: {len(starts) - len(right)} wrong answers")
assert right == list(range(1, 361 - AWAY))              # wrong only if the cake was back for less than 20 pictures
