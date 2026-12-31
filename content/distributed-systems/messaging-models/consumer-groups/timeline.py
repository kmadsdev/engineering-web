# The slow motion: member C3 loses power, in the classic protocol and in the one of KIP-848. All times in ms.
# Set: 0.5 ms round trip, 3 ms until the coordinator's own log has a change on two servers, 10 ms per record,
# 10 records/s in each of 12 partitions. Run: python3 timeline.py [new]
import sys
RTT, STORE, WORK, RATE = 0.5, 3.0, 10.0, 10
LAST_BEAT, LAST_COMMIT, SESSION = -1_000, -600, 45_000
BEATS = {"C2": 44_800, "C4": 45_500, "C1": 46_300}            # the first heartbeat of each after the session ended
NEW_BEATS = {"C2": 45_250, "C4": 46_500, "C1": 47_750}        # the new protocol calls every 5 s: evenly spread
GAINS = {"C1": 6, "C2": 7, "C4": 8}                           # sticky. The default, range, moves partition 3 too
DONE = 8_020                                                  # last record of partition 8 that C3 finished
NEXT = DONE + 1 - RATE * -LAST_COMMIT // 1000                 # what the last commit says

def classic():
    out = max(LAST_BEAT, LAST_COMMIT) + SESSION                 # here a commit counts as a sign of life too
    rows = [(LAST_BEAT, "C3", "Heartbeat, generation 6 -> OK"),
            (LAST_COMMIT, "C3", f"OffsetCommit, partition 8: next is {NEXT:,}"),
            (0, "C3", f"loses power. Record {DONE:,} is done, nobody knows"),
            (out, "coordinator", f"{SESSION // 1000} s without C3: it's out. PreparingRebalance")]
    joined = {}
    for m, t in BEATS.items():
        rows.append((t + RTT / 2, m, "Heartbeat, generation 6 -> REBALANCE_IN_PROGRESS"))
        joined[m] = t + RTT + WORK + RTT + STORE + RTT / 2      # answer, one record in hand, commit, JoinGroup arrives
        rows.append((joined[m], m, "commits, gives up its partitions, JoinGroup has arrived"))
    all_in = max(joined.values())
    rows.append((all_in, "coordinator", "all three have joined: generation 7, C1 is the leader"))
    given = all_in + RTT + STORE                                # answer to C1, its SyncGroup, the assignment is stored
    rows.append((given, "coordinator", "C1's assignment is stored, SyncGroup is answered"))
    first = given + RTT / 2 + RTT + RTT + WORK                  # answer, OffsetFetch, Fetch, the work
    rows.append((first, "C4", f"has read the commit ({NEXT:,}) and finished record {NEXT:,} a second time"))
    return rows, first, {m: first - (t + RTT + WORK) for m, t in BEATS.items()}

def new():
    rows = [r for r in classic()[0][:3]]
    rows[0] = (LAST_BEAT, "C3", "ConsumerGroupHeartbeat, epoch 6 -> OK")
    rows.append((LAST_BEAT + SESSION, "coordinator", f"{SESSION // 1000} s without C3: it's out. Group epoch 7"))
    first = {}
    for m, t in NEW_BEATS.items():
        got = t + RTT / 2 + STORE
        rows.append((got, m, f"heartbeat -> epoch 7, and partition {GAINS[m]} on top"))
        first[m] = got + RTT / 2 + RTT + RTT + WORK
    rows.append((first["C4"], "C4", f"finishes record {NEXT:,} a second time"))
    return sorted(rows), first, {m: 0.0 for m in BEATS}

def waiting(first, until=70_000, step=100):
    """Records of partition 8 that wait, every 100 ms. Its new owner works on it with what 3 other partitions leave."""
    drain = 1000 / WORK - 3 * RATE                              # records/s
    line = [(t, (DONE + 1 - NEXT if t >= 0 else 0) + RATE * max(t, 0) / 1000) for t in range(-2_000, int(first), step)]
    peak = 6 + RATE * first / 1000
    line += [(t, max(0.0, peak - (drain - RATE) * (t - first) / 1000)) for t in range(int(first) + 1, until, step)]
    return line, peak, first + peak / (drain - RATE) * 1000

if __name__ == "__main__":
    way = new if "new" in sys.argv else classic
    rows, first, stop = way()
    if way is new: first = first["C4"]
    for t, who, what in rows: print(f"{t:>9,.1f}  {who:<11}  {what}")
    print("healthy partitions stand still:", ", ".join(f"{m} {s / 1000:.1f} s" for m, s in sorted(stop.items())))
    line, peak, empty = waiting(first)
    print(f"partition 8: {peak:.0f} records wait at {first / 1000:.1f} s, none at {empty / 1000:.1f} s")
    if way is classic:                                          # range gives 6 and 7 to C2: two piles, the same spare time
        both = 2 * (6 + RATE * first / 1000)
        print(f"partitions 6 and 7, both with C2: {both:.0f} records wait, none at {first / 1000 + both / (1000 / WORK - 4 * RATE):.1f} s")
    print(f"waiting for the 45 s to end: {(max(LAST_BEAT, LAST_COMMIT if way is classic else LAST_BEAT) + SESSION) / first:.0%} of the time to the first record")
    assert NEXT == 8_015 and abs(peak - (6 + 10 * first / 1000)) < 1e-9
