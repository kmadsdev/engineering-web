"""Step 4: several cooks and a clock that is only played. Run: python3 step4.py 2"""
import heapq
import sys
from step1 import ARROWS, MINUTES, before
from step3 import followers, order

NAMES = ["Apolline", "Dragan", "guest 1", "guest 2"]

def rest(minutes, arrows):
    """The longest chain from the start of each step to the end of everything."""
    after, value = followers(arrows), {}
    for step in reversed(order(minutes, arrows)):            # from the end to the front
        value[step] = minutes[step] + max((value.get(a, 0) for a in after.get(step, [])), default=0)
    return value

def cook(minutes, arrows, cooks, by_list=False):
    """A free cook takes the ready step with the longest chain behind it, or the first in the list."""
    needs = before(minutes, arrows)
    chain = dict.fromkeys(minutes, 0) if by_list else rest(minutes, arrows)
    clock, done, waiting, free, busy, log = 0, set(), list(minutes), list(range(cooks)), [], []
    while waiting or busy:
        ready = sorted((s for s in waiting if done.issuperset(needs[s])), key=lambda s: -chain[s])
        for step in ready[:len(free)]:
            who = free.pop(0)
            waiting.remove(step)
            heapq.heappush(busy, (clock + minutes[step], who, step))
            log.append((clock, clock + minutes[step], who, step))
        if not busy:
            raise ValueError("a circle: " + ", ".join(map(str, waiting)) + " wait for each other")
        clock = busy[0][0]
        while busy and busy[0][0] == clock:                  # all who finish at this minute
            _, who, step = heapq.heappop(busy)
            done.add(step)
            free = sorted(free + [who])
    return clock, log

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("1", "2", "3", "4"):
        sys.exit("How many cooks? python3 step4.py 1, 2, 3 or 4")
    end, log = cook(MINUTES, ARROWS, int(sys.argv[1]))
    for start, stop, who, step in log:
        print(f"minute {start:2} to {stop:2}  {NAMES[who]:9} {step}")
    print("breakfast is out after", end, "minutes")
