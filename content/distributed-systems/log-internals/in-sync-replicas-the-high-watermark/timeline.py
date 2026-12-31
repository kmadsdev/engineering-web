# The two slow motions of Level 3: record 104 on its way to "visible", and the change from B1 to B2.
# Run: python3 timeline.py commit | failover
import sys

WAY, APPEND, BUSY = 0.3, 0.05, 0.4            # ms: one way, one append, B3 is busy with other partitions
WAIT = 500                                     # ms: how long a question without an answer may wait at the leader

def commit():
    at_b1 = WAY
    b1 = at_b1 + APPEND                        # in B1's log, both waiting questions are answered
    copies = b1 + WAY                          # the record reaches B2 and B3
    b2, b3 = copies + APPEND, copies + BUSY + APPEND
    know2, know3 = b2 + WAY, b3 + WAY          # their next questions reach B1
    seen = know3 + WAY
    assert round(b1, 2) == 0.35 and round(know2, 2) == 1.0 and round(know3, 2) == 1.4 and round(seen, 2) == 1.7
    return [(0, "the producer sends record 104"),
            (b1, "it's in B1's log. B1 answers both waiting questions with it"),
            (b2, 'it\'s in B2\'s log. B2 asks: "105, please"'),
            (know2, "B1 hears that B2 has 104. B3 is missing"),
            (b3, 'it\'s in B3\'s log. B3 asks: "105, please"'),
            (know3, "B1 hears it. The high watermark goes from 104 to 105"),
            (seen, "the producer has its yes, and the consumer has the record"),
            (know2 + WAIT, "without a new record: B1 answers B2's question, empty, with the high watermark"),
            (know2 + WAIT + WAY, "B2 knows the high watermark 105"),
            (know3 + WAIT + WAY, "B3 knows it too")]

def failover():
    fenced = 9000 - 1000                       # the last heartbeat came 1 s before the crash
    leads = fenced + 10
    sale = 8020                                # a stranger's record reaches B2
    seen = sale + APPEND + WAY + APPEND + WAY  # B3 copies it and asks for the next one
    back = 60000
    asked = back + WAY
    cut = asked + WAY
    copied = cut + WAY + WAY + APPEND          # B1 asks for 105 and gets 105 to 107
    level = copied + WAY
    assert round(seen, 2) == 8020.70 and round(level, 2) == 60001.55
    return [(0, "record 105 (Orla) is in B1's log, nowhere else. B1's process crashes"),
            (fenced, "9 s after its last heartbeat the controller gives up on B1. New list: B2, B3"),
            (leads, "B2 leads and notes: epoch 8 begins at 105"),
            (seen, "another record 105 (a stranger) is on B2 and B3. The high watermark is 106"),
            (back, 'B1 is back and asks: "106, please. My last record is from epoch 7"'),
            (asked, 'B2 answers: "epoch 7 ends at 105"'),
            (cut, 'B1 cuts its record 105 off and asks: "105, please"'),
            (copied, "B1 has B2's records 105, 106 and 107"),
            (level, "B2 hears it. B1 is level again, and back on the list a moment later")]

def show(ms):
    return f"{ms:.2f} ms" if ms < 1000 else f"{ms / 1000:.4f} s"

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("commit", "failover"):
        sys.exit("say commit or failover")
    for ms, what in {"commit": commit, "failover": failover}[sys.argv[1]]():
        print(f"{show(ms):>10}  {what}")
