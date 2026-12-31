# Exercise 2: Ana sends Bruno 100, Bruno sends Ana 30, at the same moment. Each shard has promised its row
# to another transfer. What if the second question waits instead of hearing no? Run: python3 ex2.py
def play(first, second, patience):
    """Two transfers take their rows one after the other. A turn is one step of time."""
    want = {"T1": list(first), "T2": list(second)}
    holder, waits, log = {}, {"T1": 0, "T2": 0}, []
    for turn in range(1, 12):
        for tx in ("T1", "T2"):
            if not want[tx]:
                continue
            row = want[tx][0]
            if holder.get(row) in (None, tx):
                holder[row] = tx
                want[tx].pop(0)
                if not want[tx]:                   # it has both rows: commit, and let go
                    log.append(f"{tx} commits in turn {turn}")
                    holder = {r: t for r, t in holder.items() if t != tx}
            else:
                waits[tx] += 1
                if waits[tx] == (patience if tx == "T1" else patience + 2):     # not both at once
                    log.append(f"{tx} gives up in turn {turn}")
                    want[tx] = []
                    holder = {r: t for r, t in holder.items() if t != tx}
    return ", ".join(log) or "nobody ever finishes"

A, B = "Ana's row on shard 3", "Bruno's row on shard 7"
print("each its own row first, no limit:   ", play([A, B], [B, A], 99))
print("each its own row first, limit 3:    ", play([A, B], [B, A], 3))
print("both take shard 3 first, no limit:  ", play([A, B], [A, B], 99))
