# What everybody waits while somebody reads old data. A broker answers with 3 network threads, each has a third of the connections.
# An answer from memory takes 0.02 ms of a thread. An old one of 1 MB leaves in 10 pieces of 0.1 MB: the thread itself waits for the disk,
# 10 ms for the arm before the first piece and 0.67 ms for each piece (150 MB/s). Four disks, one request at a time on each.
import heapq, random

HOT, ARM, PIECE, PIECES, THINK = 0.02, 10.0, 100 / 150, 10, 5.0          # ms


def run(readers, threads=3, limit=None, seconds=120, seed=1):
    rng, waits, got, end = random.Random(seed), [], 0, seconds * 1000.0
    disk = [0.0] * 4
    spare = [[] for _ in range(threads)]                                 # (time, reader): the next answer can begin
    going = [[] for _ in range(threads)]                                 # [reader, pieces left]: answers on their way
    gap = PIECES * 100 * readers / limit if limit else 0                 # ms between two answers for one reader under the limit
    for r in range(readers):
        heapq.heappush(spare[r % threads], (rng.uniform(0, max(gap, THINK)), r))
    ask = [rng.expovariate(1 / 20.0) for _ in range(threads)]            # everybody else: a question every 20 ms for each thread
    writes, jobs = [[] for _ in range(threads)], [[] for _ in range(threads)]
    clock = [(0.0, t) for t in range(threads)]
    while clock:
        now, t = heapq.heappop(clock)
        if now >= end:
            continue
        if not jobs[t]:                                                  # a new round: everything that's ready, in any order
            while spare[t] and spare[t][0][0] <= now:
                going[t].append([heapq.heappop(spare[t]), PIECES])
            jobs[t] = [("w", x) for x in writes[t]] + [("c", x) for x in going[t]]
            writes[t] = []
            while ask[t] <= now:
                jobs[t].append(("r", ask[t]))
                ask[t] += rng.expovariate(1 / 20.0)
            rng.shuffle(jobs[t])
            if not jobs[t]:
                heapq.heappush(clock, (min([ask[t]] + [s for s, _ in spare[t][:1]]), t))
                continue
        kind, x = jobs[t].pop()
        if kind == "c":
            (began, reader), left = x
            d = reader % 4
            now = disk[d] = max(now, disk[d]) + PIECE + (ARM if left == PIECES else 0)
            x[1] -= 1
            got += 0.1
            if x[1] == 0:
                going[t].remove(x)
                heapq.heappush(spare[t], (max(now + THINK, began + gap), reader))
        else:
            now += HOT
            if kind == "r":
                writes[t].append(x)                                      # read in this round, answered in the next one
            else:
                waits.append(now - x)
        heapq.heappush(clock, (now, t))
    waits.sort()
    return waits[len(waits) // 2], waits[int(len(waits) * 0.99)], sum(w > 2 for w in waits) / len(waits), got / seconds


if __name__ == "__main__":
    print("connections that read old data      median       p99   waits over 2 ms   MB/s for the student")
    rows = [(n, 3, None, "") for n in (0, 1, 3, 6, 12, 24, 64)]
    rows += [(64, 12, None, ", 12 network threads"), (1, 12, None, ", 12 network threads"), (64, 3, 10, ", limit 10 MB/s")]
    for n, threads, limit, note in rows:
        med, p99, hit, got = run(n, threads, limit)
        print(f"{str(n) + note:32}{med:8.2f} ms{p99:7.2f} ms{100 * hit:14.1f} %{got:15.0f}")
    med, p99, hit, got = run(1)
    cycle = ARM + PIECES * PIECE + THINK                                 # by hand: 10 + 6.67 + 5 = 21.7 ms for 1 MB
    assert abs(got - 1000 / cycle) < 2                                   # 46 MB/s
    longer = (ARM + PIECE - 2) / cycle / 3                               # one thread of three, and there the first 8.67 ms of the long sleep
    print(f"by hand for 1 connection: {100 * longer:.0f} % wait over 2 ms, without those that queue behind others")
    assert longer < hit < longer + 0.03
