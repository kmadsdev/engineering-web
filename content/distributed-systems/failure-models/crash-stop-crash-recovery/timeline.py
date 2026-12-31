# The times of the slow motion: S3 is asked twice in term 8, and loses power in between.
# Run: python3 timeline.py [speak | write]          All times in ms, all values from the reference table.
import sys

WAY, FLUSH = 0.3, 0.9                     # one way through the network, a usual flush
SLOW = 3.0                                # the flush of S3 in this run: longer than the 2 ms until the cut
CUT, BACK, TRY = 2.3, 8002.3, 8100.0      # power gone, S3 back, S5's next try
PATIENCE = 300.0                          # a leader that hears no majority for so long gives up

def run(speaks_first, flush):
    log = [(0.0, "S2 asks S3 and S4 for a vote in term 8")]
    asked = WAY
    said = asked if speaks_first else asked + flush
    promised = said < CUT                 # did the yes leave before the power went?
    durable = asked + flush < CUT         # did the vote reach the disk?
    if promised:
        log.append((said, "S3 says yes to S2"))
        log.append((max(said + WAY, asked + FLUSH + WAY), "S2 has S2, S3, S4 = 3 votes: leader of term 8"))
        log.append((CUT + PATIENCE, "S2 has heard only S4 for 300 ms, and steps down"))
    if durable:
        log.append((asked + flush, "the vote is on S3's disk"))
    log.append((CUT, "S3 loses power"))
    log.append((BACK, f"S3 is back. Its disk says: {'term 8, voted for S2' if durable else 'term 7, voted for S1'}"))
    trial = TRY + 2 * WAY                 # PreVote: would you vote for me? One round trip
    ask = trial + FLUSH                   # S5 writes its vote for itself
    log.append((TRY, "S5 asks S1 and S3 whether they would vote for it"))
    if durable:                           # S3 is in term 8 and has a leader's vote on its disk. S5 follows to term 8
        log.append((TRY + WAY + 0.0, "S3 answers S5: no, I'm in term 8 and my vote is given"))
    else:
        log.append((ask, "S5 has written its own vote, and asks S1 and S3 in term 8"))
        yes = ask + WAY + (0 if speaks_first else FLUSH)
        log.append((yes, "S3 says yes to S5"))
        log.append((max(yes, ask + WAY + FLUSH) + WAY, "S5 has S5, S1, S3 = 3 votes: leader of term 8"))
    leaders = promised + (not durable)
    print("S3 speaks first" if speaks_first else f"S3 writes first, its flush takes {flush} ms")
    for t, what in sorted(log):
        print(f"{t:9,.1f}  {what}")
    print(f"           leaders of term 8: {leaders}\n")
    return leaders

part = sys.argv[1:] or ["speak", "write"]
if "speak" in part:
    assert run(True, SLOW) == 2
if "write" in part:
    assert run(False, SLOW) == 1          # cut in the middle of the flush: S2 never heard a yes
    assert run(False, FLUSH) == 1         # flushed in time: S5 is refused
