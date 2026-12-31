# 1,000 power cuts at random moments of a trip, and what the restarted engine leaves behind. Run: python3 kills.py
# A call: 20 ms there, 260 of work, 20 back. A cancellation: 20, 60, 20. A note: 1 ms. Restart after 100 ms.
# What a company has received, it finishes, also when the caller is dead.
import random

STEPS, NOTE, DONE, CALL, CHECK, CANCEL, RESTART = ["hotel", "card", "flight", "email"], 1, 280, 300, 80, 100, 100

def ends(before, fixed, marker, back, kill, log=True):
    """How often each company did its work for good. before: a note before the call. fixed: the same number every time."""
    t, notes, booked, canceled = 0, {}, [], {}          # booked: (step, number, moment of its commit)
    for step in STEPS:                                  # the first life
        if before:
            t += NOTE
            if t > kill: break
            notes[step] = "call"
        booked.append((step, step, t + DONE))           # the request is out
        t += CALL + NOTE
        if t > kill: break
        notes[step] = "yes"
    if log and len(notes) < 4 or "call" in notes.values():
        t = kill + RESTART                              # the second life
        if back and "flight" not in notes:
            for step in reversed(list(notes)):
                t += NOTE if before else 0
                canceled[step] = t + CHECK
                t += CANCEL + NOTE
        else:
            for step in STEPS:
                if notes.get(step) != "yes":
                    t += NOTE if before else 0
                    booked.append((step, step if fixed else step + " again", t + DONE))
                    t += CALL + NOTE
    done = {step: set() for step in STEPS}
    for step, number, moment in booked:
        if step in canceled and (canceled[step] >= moment or marker):
            continue                                    # undone, or refused because the marker was there first
        done[step].add(number)
    return [len(done[step]) for step in STEPS]

WAYS = [("nothing written", dict(before=False, fixed=False, marker=False, log=False)),
        ("note after the call, new number", dict(before=False, fixed=False, marker=False)),
        ("note after the call, same number", dict(before=False, fixed=True, marker=False)),
        ("note before the call, same number", dict(before=True, fixed=True, marker=False)),
        ("the same, and a marker", dict(before=True, fixed=True, marker=True))]

def wrong(way, back, kill):
    return ends(back=back, kill=kill, **way) not in ([1] * 4, [0] * 4)

def share(way, back):                                   # every tenth of a millisecond instead of 1,000 random ones
    length = 4 * (CALL + NOTE + (NOTE if way["before"] else 0))
    return sum(wrong(way, back, k / 10) for k in range(length * 10)) / (length * 10)

if __name__ == "__main__":
    print("wrong trips after 1,000 power cuts      goes on        turns around")
    for name, way in WAYS:
        cells = []
        for back in False, True:
            dice = random.Random(311)
            length = 4 * (CALL + NOTE + (NOTE if way["before"] else 0))
            cells.append(f"{sum(wrong(way, back, dice.uniform(0, length)) for _ in range(1000)):5} ({share(way, back):6.1%})")
        print(f"{name:36} {cells[0]}  {cells[1]}")
    assert share(WAYS[4][1], True) == share(WAYS[4][1], False) == 0
    # by hand: forgotten during hotel, card or flight = three of four equal steps
    assert abs(share(WAYS[0][1], False) - 3 / 4) < 0.001
    # by hand: the cancellation is checked 100 + 1 + 80 ms after the cut, the booking lands 280 ms after it was sent.
    # So it's too early in the first 99 ms of the hotel's and of the card's call, out of 1,208 ms
    assert abs(share(WAYS[3][1], True) - 2 * (280 - 181) / 1208) < 0.001
