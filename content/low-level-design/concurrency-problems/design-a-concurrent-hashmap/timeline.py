"""Moving day, computed. Run it with: python3 timeline.py
One hook takes one minute (in the slow motion of Level 3: 50 ns), a range is two hooks, from the right."""
import heapq

ROW, RANGE = 8, 2
START = {"Mbali": 0.0, "Jacinta": 1.5, "Nilo": 3.25}
LOOKS = (2.5, 4.5)                          # Zofia looks for jacket 11 at these times

def clock(t): return "%d:%02d" % (t, round(t % 1 * 60))

def plan():
    events, signs = [], {}
    free, left = ROW, ROW                   # hooks nobody has taken, hooks without a sign
    queue = [(t, 0, who, None) for who, t in START.items()] + [(t, 1, "Zofia", None) for t in LOOKS]
    heapq.heapify(queue)
    while queue:
        t, _, who, job = heapq.heappop(queue)
        if who == "Zofia":
            events.append((t, who, "finds the arrow on hook 3, takes 11 from hook 11" if 3 in signs
                           else "looks at hook 3, finds 11: no arrow there yet"))
            continue
        if job is None and who == "Nilo":
            assert 3 in signs
            events.append((t, who, "wants to hang 19 on hook 3 and finds the arrow"))
        if job is not None:
            hook, last = job
            signs[hook] = t
            left -= 1
            events.append((t, who, "hook %d done, arrow hangs" % hook))
            if left == 0:
                events.append((t, who, "all 8 arrows hang: the new row is the row"))
            if hook > last:
                heapq.heappush(queue, (t + 1, 0, who, (hook - 1, last)))
                continue
        if free > 0:
            free -= RANGE
            events.append((t, who, "takes hooks %d and %d" % (free + 1, free)))
            heapq.heappush(queue, (t + 1, 0, who, (free + 1, free)))
        else:
            events.append((t, who, "hangs 19 on hook 3 of the new row" if who == "Nilo" else "finds nothing left to take"))
    assert sorted(signs) == list(range(ROW)) and left == 0
    return events

if __name__ == "__main__":
    for t, who, what in plan():
        print("%s  %4d ns  %-8s %s" % (clock(t), round(t * 50), who, what))
