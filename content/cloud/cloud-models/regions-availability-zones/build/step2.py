"""Step 2: the same rule in milliseconds. A copy is written, answers, and the leader waits for the second one."""
MS_PER_KM = 0.0049                      # light in glass, one way
FLUSH = 0.9                             # ms until a record is safely on a disk
class Copy:
    def __init__(self, name, zone, region="R1"):
        self.name, self.zone, self.region, self.log = name, zone, region, {}
def one_way(a, b):                      # ms between two copies
    km = 1000 if a.region != b.region else 60 if a.zone != b.zone else 0
    return km * MS_PER_KM
def write(leader, copies, order, now, need, slow=None):
    """Send to everybody at once. Return the moment at which `need` copies have answered."""
    answers = []
    for c in copies:
        flush = 12.0 if c.name == slow else FLUSH
        c.log[order] = now + one_way(leader, c) + flush
        answers.append((c.log[order] + one_way(c, leader), c.name))
    return sorted(answers)[need - 1]

if __name__ == "__main__":
    A, B, C, R2 = Copy("A", "A"), Copy("B", "B"), Copy("C", "C"), Copy("R2", "D", "R2")
    for text, copies, need in [("one zone", [A], 1), ("three zones, wait for 2", [A, B, C], 2),
                               ("three zones, wait for 3", [A, B, C], 3), ("wait for the other region", [A, R2], 2)]:
        ms, who = write(A, copies, 7731, 0.0, need, slow="C")
        print(f"{text:26} green tick after {ms:6.3f} ms, the answer that counted came from {who}")
