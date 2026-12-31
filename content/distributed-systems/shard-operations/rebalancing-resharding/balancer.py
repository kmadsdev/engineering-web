# A balancer at noon, minute by minute. Run: python3 balancer.py
# 16 servers. Customers keep each disk 55 % busy, shard 3's 80 %. A copy of 1.95 GB wants 25 % of two disks (50 MB/s of 200).
# A disk that's asked for more than 100 % serves everybody in proportion, so copies take longer too.
STEP, SLOT_MB, DISK = 5, 1953.125, 200                      # seconds, MB, MB/s
FULL = 6400                                                 # a disk at 100 %, in whole parts, so that no rounding decides

def run(speed=50, own=True, single=False, band=False, planned=False, customers=1.0, minutes=60, every=10):
    # own: takes its own copies for customers. single: one copy at a time for each server. band: only from 10 % above the mean on
    # planned: a slot counts for its new server as soon as its copy is ordered
    slots = {n: [round((80 if n == 3 else 55) * customers)] * 64 for n in range(16)}
    moves, busy, log, gb, started, over = [], {}, [], 0.0, 0, 0
    for t in range(0, minutes * 60, STEP):
        work = {n: sum(slots[n]) + sum(m[2] for m in moves if m[0] == n) for n in slots}    # customers: until the end they ask the old server
        copies = {n: sum(n in m[:2] for m in moves) for n in slots}
        busy = {n: work[n] + copies[n] * speed * FULL // DISK for n in slots}
        slower = {n: max(1, busy[n] / FULL) for n in slots}
        for m in moves: sent = speed * STEP / max(slower[m[0]], slower[m[1]]); m[3] -= sent; gb += sent / 1000
        for m in [m for m in moves if m[3] <= 0]: slots[m[1]].append(m[2]); moves.remove(m)
        worst = max(busy.values()); log.append((t / 60, busy[3] / FULL, worst / FULL)); over += worst > FULL
        if t % every: continue
        seen = {n: sum(slots[n]) + sum(m[2] for m in moves if m[1] == n) for n in slots} if planned else busy if own else work
        full, empty = max(seen, key=seen.get), min(seen, key=seen.get)
        go = slots[full] and (seen[full] * 160 > sum(work.values()) * 11 if band else seen[full] - seen[empty] > FULL // 20)
        if single and (copies[full] or copies[empty]): go = False
        if go: moves.append([full, empty, slots[full].pop(), SLOT_MB]); started += 1
    end = {n: sum(slots[n]) for n in slots}
    return dict(log=log, started=started, gb=gb, over=over * STEP / 60, peak=max(b for _, _, b in log), fullest=max(end.values()) / FULL, open=len(moves))

CALM = dict(own=False, single=True, band=True)
RUNS = {"hasty, at noon": {}, "  only: 10 MB/s": dict(speed=10), "  only: the band": dict(band=True), "  only: customers count": dict(own=False),
        "  only: orders count": dict(planned=True), "  only: one copy a server": dict(single=True), "calm, 50 MB/s at noon": CALM, "calm, 10 MB/s at noon": dict(CALM, speed=10),
        "calm, 50 MB/s at night": dict(CALM, customers=0.4)}

if __name__ == "__main__":
    print("an hour of balancing        moves    copied   worst disk   minutes above 100 %   fullest afterwards")
    for name, how in RUNS.items():
        r = run(**how)
        print(f"{name:26} {r['started']:6} {r['gb']:7.0f} GB {r['peak']:9.0%} {r['over']:15.0f} {r['fullest']:23.0%}   {r['open']} still open")
