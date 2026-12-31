from step4 import club
from step5 import BLOCK, pack, size

def runs(low):                                 # [2, 3, 4, 9] -> [(2, 2), (9, 0)]
    out = []
    for v in low:
        if out and v == out[-1][0] + out[-1][1] + 1:
            out[-1] = (out[-1][0], out[-1][1] + 1)
        else:
            out.append((v, 0))
    return out

def bytes_of(low):                             # list, card, runs
    return 2 * len(low), BLOCK // 8, 2 + 4 * len(runs(low))

assert runs([2, 3, 4, 9]) == [(2, 2), (9, 0)]
morning = list(range(1_000, 31_000))           # 30,000 members who joined one after the other
lists, _ = club()
strewn = sorted(m for m in lists["active"] if m < BLOCK)
for name, low in [("in a row", morning), ("strewn", strewn)]:
    print(f"{name:9}{len(low):6,} members  list {bytes_of(low)[0]:6,}  card {bytes_of(low)[1]:5,}  runs {bytes_of(low)[2]:6,} bytes")
