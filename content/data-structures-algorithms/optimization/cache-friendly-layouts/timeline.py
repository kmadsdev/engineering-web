"""Boxes that come one after the other, and somebody who works on them. Run: python3 timeline.py scene | lines"""
import sys


def run(items, per_box, first, gap, work, ahead=True, places=2):
    """Times at which each box arrives and each item is done. ahead: the next box is fetched without being asked"""
    arrive, done = [], []
    for box in range((items + per_box - 1) // per_box):
        if box == 0:
            t = first
        elif ahead:                              # one after the other, and only if a place on the desk is free
            t = arrive[-1] + gap
            if box >= places:
                t = max(t, done[(box - places + 1) * per_box - 1])
        else:                                    # she asks when she has finished the box
            t = done[-1] + first
        arrive.append(t)
        for _ in range(min(per_box, items - box * per_box)):
            t = max(t, done[-1] if done else 0) + work
            done.append(t)
    return arrive, done


def clock(s):
    return "%d min %02d s" % (s // 60, s % 60)


if sys.argv[1:] == ["scene"]:
    print("1,000 birthdays, a trip takes 60 s, reading one sheet 1 s")
    print("%-22s %6s %14s %18s" % ("", "boxes", "she asks", "he thinks ahead"))
    for name, per in (("folders, 16 in a box", 16), ("sheets, 256 in a box", 256)):
        a, asked = run(1000, per, 60, 60, 1, ahead=False)
        _, ahead = run(1000, per, 60, 60, 1)
        print("%-22s %6d %14s %18s" % (name, len(a), clock(asked[-1]), clock(ahead[-1])))
    assert asked[-1] == 4 * 60 + 1000 and ahead[-1] == 60 + 1000          # sheets, by hand
    assert run(1000, 16, 60, 60, 1)[1][-1] == 63 * 60 + 8                 # folders, by hand: the last box holds 8
elif sys.argv[1:] == ["lines"]:
    GAP, N = 64 / 37, 1000000                    # ns per line of 64 bytes at 37 GB/s
    CYCLE = 1 / 3.7
    fa, fd = run(N, 1, 100, GAP, CYCLE, places=512)
    sa, sd = run(N, 16, 100, GAP, CYCLE, places=512)
    print("REF-M: first line after 100 ns, then one every %.2f ns, one birthday per cycle of %.2f ns" % (GAP, CYCLE))
    print("%9s %16s %16s" % ("time", "folders: done", "sheets: done"))
    for t in (100, 100.3, 101.8, 104.4, 108.8, 200, 1000):
        print("%6.1f ns %16d %16d" % (t, sum(x <= t + 1e-9 for x in fd[:1000]), sum(x <= t + 1e-9 for x in sd[:5000])))
    print("all 1,000,000: folders %.2f ms, sheets %.2f ms\nif each line waited for the one before: %.0f and %.1f ms"
          % (fd[-1] / 1e6, sd[-1] / 1e6, N * (100 + CYCLE) / 1e6, (N / 16 * 100 + N * CYCLE) / 1e6))
    assert abs(fd[-1] - (100 + (N - 1) * GAP + CYCLE)) < 1 and abs(sd[-1] - (100 + N * CYCLE)) < 1
else:
    sys.exit(__doc__)
