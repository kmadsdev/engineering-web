"""Two price changes, three readers: all 7,207,200 orders, counted for five ways."""
from functools import lru_cache

WAYS = ["commit, then write the new copy", "delete, then commit", "commit, then delete",
        "the same, older never replaces newer", "the same, and a delete leaves its number"]

@lru_cache(None)
def count(way, db, copy, floor, writers, readers):
    """How many orders are left from here, and how many of them end with an old copy."""
    total = wrong = 0
    for i, (done, mine) in enumerate(writers):
        if done == 2: continue
        d, c, f, m = db, copy, floor, mine
        if done == (1 if way == 1 else 0): d = m = db + 1          # commit makes version 8, then 9
        elif way == 0: c = mine                                    # write the copy, whatever is there
        else: c, f = 0, (max(floor, mine) if way == 4 else 0)      # delete, 0 = no copy
        t, w = count(way, d, c, f, writers[:i] + ((done + 1, m),) + writers[i+1:], readers)
        total, wrong = total + t, wrong + w
    for i, (done, seen) in enumerate(readers):
        if done == 3: continue
        c, s = copy, seen
        if done == 0: s = -1 if copy else 0                        # -1 = found a copy, nothing to do
        elif done == 1 and seen == 0: s = db
        elif done == 2 and seen > 0 and seen >= floor and (way < 3 or seen > copy): c = seen
        t, w = count(way, db, c, floor, writers, readers[:i] + ((done + 1, s),) + readers[i+1:])
        total, wrong = total + t, wrong + w
    return (total, wrong) if total else (1, int(copy not in (0, db)))

if __name__ == "__main__":
    for way, name in enumerate(WAYS):
        total, wrong = count(way, 7, 0, 0, ((0, 0),) * 2, ((0, 0),) * 3)
        print(f"{name:42} {wrong:>9,} of {total:,} orders end wrong = {wrong / total:6.2%}")
