# The camera, the queue and the encoder in whole numbers: 60 frames a second come, 50 go, 30 may wait.
# Run: python3 frames.py [steps | rules | burst | stages | check]
import sys
from collections import deque

def first_refused(rin, rout, room):
    """The number of the first frame that finds the queue full, or None."""
    return None if rin <= rout else room * rin // (rin - rout) + 2

def run(rule, arrivals, work, room, mark=None):
    """arrivals: times in ticks. The encoder needs `work` ticks a frame. At a tie it takes before the frame comes."""
    row, free_at, shift, skip = deque(), 0, 0, False
    out = dict(taken=[], lost=[], met_full=None, most=0, curve=[])
    def take_until(now):
        nonlocal free_at
        while row and max(free_at, row[0][1]) <= now:
            number, made = row.popleft()
            start = max(free_at, made)
            out["taken"].append((number, made, start))
            free_at = start + work
    for number, planned in enumerate(arrivals, 1):
        made = now = planned + shift
        take_until(now)
        if len(row) == room:
            out["met_full"] = out["met_full"] or number
        refuse = False
        if rule == "thin" and len(row) >= mark:         # above the mark only every second one may come
            skip = not skip
            refuse = skip
        if refuse or (len(row) == room and rule in ("newest", "thin")):
            out["lost"].append(number)
        else:
            if len(row) == room and rule == "oldest":
                out["lost"].append(row.popleft()[0])
            elif len(row) == room:                      # wait: the camera holds the frame and stands still
                shift += free_at - now
                now = free_at
                take_until(now)
            row.append((number, made))
            take_until(now)
        out["most"] = max(out["most"], len(row))
        out["curve"].append((now, len(row)))
        assert number == len(out["taken"]) + len(out["lost"]) + len(row)
    out["inside"] = [n for n, _ in row]
    return out

TICKS = 600                                             # a second: 60/s = 10 ticks, 50/s = 12, 100/s = 6, 40/s = 15
camera = lambda seconds: list(range(0, seconds * TICKS, 10))
ms = lambda ticks: ticks * 1000 / TICKS

def steps():
    out = run("newest", camera(4), 12, 30)
    begin = {n: t for n, _, t in out["taken"]}
    rows = [(t, 0, f"the encoder takes {n}") for n, t in begin.items() if 151 <= n <= 152]
    for number in range(180, 184):
        rows.append(((number - 1) * 10, 1, f"frame {number} " + ("finds no place" if number in out["lost"] else "gets a place")))
    first_full = next(i for i, (_, n) in enumerate(out["curve"], 1) if n == 30)
    print(f"frame {first_full} fills the last place for the first time, at {ms((first_full - 1) * 10):.1f} ms")
    for now, _, words in sorted(rows):
        waiting = [n for n in range(1, now // 10 + 2) if n not in out["lost"] and begin.get(n, 10**9) > now]
        if words.startswith("the encoder") and now % 10 == 0:
            waiting = waiting[:-1]                      # at a tie it takes before the frame comes
        print(f"{ms(now):7.1f} ms   {words:26}  waiting: {waiting[0]} to {waiting[-1]}, {len(waiting)} of 30")

def rules():
    print("60 seconds with 60 frames/s in and 50/s out")
    print("rule    places   made  encoded  lost  age when it's encoded (last 10 s)")
    for rule, room in [("wait", 30), ("newest", 30), ("oldest", 30), ("thin", 30), ("newest", 1), ("oldest", 1)]:
        out = run(rule, camera(60), 12, room, mark=24)
        end = out["curve"][-1][0] if rule != "wait" else 60 * TICKS
        taken = [x for x in out["taken"] if x[2] < 60 * TICKS]
        ages = [ms(t - made) for _, made, t in taken if t >= 50 * TICKS]
        offered = sum(made < 60 * TICKS for made in arrivals_of(out)) if rule == "wait" else 3600
        print(f"{rule:6}  {room:6}  {offered:5}  {len(taken):7}  {len(out['lost']):4}  {min(ages):4.0f} to {max(ages):3.0f} ms")

def arrivals_of(out):
    return [made for _, made, _ in out["taken"]]

def burst():
    """0.5 s with 100 frames/s, then 40/s, against a lasting 60/s."""
    quick = list(range(0, 300, 6))
    calm = list(range(300, 2400, 15))
    out = run("newest", quick + calm, 12, 30)
    peak = max(n for _, n in out["curve"])
    done = next(t for t, n in out["curve"] if t > 300 and n == 0)
    print(f"burst: at most {peak} waiting, none lost: {not out['lost']}, empty again {ms(done) / 1000:.2f} s after the start")
    slow = run("newest", camera(4), 12, 30)
    print(f"60/s for good: frame {slow['met_full']} finds the queue full, {len(slow['lost'])} lost in the first 4 s")
    return out["curve"], slow["curve"]

def stages(rates=(60, 50, 25), room=30, seconds=6):
    """Camera, encoder, uploader, with a queue before each of the last two. Everybody waits politely."""
    a, b, full, tick = 0, 0, {}, 300                    # 60/s = 5 ticks, 50/s = 6, 25/s = 12
    gaps = [tick // r for r in rates]
    due, hand, made = [0, 0, 0], False, []              # when each is ready again, and the encoder's finished frame
    curve = []
    for now in range(seconds * tick):
        for _ in range(3):                              # the last station first, until nothing moves
            if now >= due[2] and b:
                b -= 1; due[2] = now + gaps[2]
            if hand and now >= due[1] and b < room:
                b += 1; hand = False
            if not hand and now >= due[1] and a:
                a -= 1; hand = True; due[1] = now + gaps[1]
            if now >= due[0] and a < room:
                a += 1; made.append(now); due[0] = now + gaps[0]
        if b == room: full.setdefault("before the uploader", now)
        if a == room: full.setdefault("before the encoder", now)
        curve.append((now / tick, a, b))
    return full, made, curve, tick

def show_stages():
    full, made, _, tick = stages()
    for name, now in full.items():
        print(f"the queue {name} is full after {now / tick:.2f} s")
    for s in (0, 1, 2, 5):
        print(f"second {s + 1}: the camera makes {sum(s * tick <= t < (s + 1) * tick for t in made)} frames")

def check():
    pairs = tested = 0
    for rin in range(1, 61):
        for rout in range(1, 61):
            pairs += 1
            row, busy_until, found = 0, 0, {}           # tick by tick: a second has rin * rout ticks
            limit = 40 * rin // (rin - rout) + 2 if rin > rout else 3 * rin
            for number in range(1, limit + 1):
                now = (number - 1) * rout
                while row and busy_until <= now:
                    row -= 1; busy_until += rin
                for room in range(1, min(row, 40) + 1):
                    found.setdefault(room, number)
                if not row and busy_until <= now:
                    busy_until = now + rin
                else:
                    row += 1
            for room in range(1, 41):
                tested += 1
                assert found.get(room) == first_refused(rin, rout, room), (rin, rout, room)
    print(f"{pairs} pairs of rates, {tested} cases with 1 to 40 places: formula and simulation agree")
    for rule in ("wait", "newest", "oldest"):
        assert run(rule, camera(20), 12, 30)["met_full"] == first_refused(60, 50, 30) == 182
    thin = run("thin", camera(60), 12, 30, mark=24)
    print(f"60 in, 50 out, 30 places: frame {first_refused(60, 50, 30)} is the first to find it full with wait, newest and oldest")
    print(f"thin out from 24 on: frame {thin['lost'][0]} is the first one lost, and at most {thin['most']} of 30 places are ever used")
    print(f"thin out with 120 in and 50 out: frame {run('thin', list(range(0, 6000, 5)), 12, 30, mark=24)['met_full']} finds the queue full")

if __name__ == "__main__":
    tasks = dict(steps=steps, rules=rules, burst=burst, stages=show_stages, check=check)
    if len(sys.argv) != 2 or sys.argv[1] not in tasks:
        raise SystemExit("python3 frames.py " + " | ".join(tasks))
    tasks[sys.argv[1]]()
