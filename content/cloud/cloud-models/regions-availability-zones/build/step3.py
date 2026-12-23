"""Step 3: take a zone away at the busiest hour and count."""
from step2 import Copy, write
GAP = 31.5                              # ms between two orders at the peak
ELECTION, SWITCH = 3_000, 600_000       # ms: the copies elect a leader; a person decides to move
FAIL, END = 10_700, 900_000             # ms: the failure, and the end of the run
def run(copies, need, dead):
    """dead(copy) is True for every copy that the failure takes. Returns ms per order, lost, refused."""
    confirmed, refused = {}, 0
    left = [c for c in copies if not dead(c)]
    if len(left) <= len(copies) // 2: pause = None      # no majority: nobody may go on
    else: pause = 0 if copies[0] in left else ELECTION  # the leader lives, or a new one is elected
    for n in range(int(END / GAP)):
        now = n * GAP
        if now < FAIL:
            confirmed[n] = write(copies[0], copies, n, now, need)[0] - now
        elif pause is not None and now >= FAIL + pause:
            confirmed[n] = write(left[0], left, n, now, need)[0] - now
        else:
            refused += 1
    lost = [n for n in confirmed if not any(n in c.log for c in left)]
    return confirmed[0], len(lost), refused
def zones():
    return [Copy("A", "A"), Copy("B", "B"), Copy("C", "C")]
def show(text, result):
    print(f"{text:34} {result[0]:5.1f} ms   lost {result[1]:4}   refused {result[2]:6,}")

if __name__ == "__main__":
    show("one copy, zone A gone", run([Copy("A", "A")], 1, lambda c: c.zone == "A"))
    show("three zones, zone A gone", run(zones(), 2, lambda c: c.zone == "A"))
    show("three zones, the region gone", run(zones(), 2, lambda c: c.region == "R1"))
