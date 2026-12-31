# Break it, in three ways. Run: python3 break1.py early       (shard 3 says yes before its line is on the disk, and crashes)
#                               python3 break1.py impatient   (shard 3 waits, gets tired of it and decides alone)
#                               python3 break1.py register    (C comes back with an empty register)
import sys
from step3 import SafeShard, SafeCoordinator

class EarlyShard(SafeShard):
    def prepare(self, tx, row, change):
        answer = super().prepare(tx, row, change)
        if answer == "yes" and self.name == "shard 3":
            self.log.pop()                         # "I'll write it down in a moment", then the power goes
            self.wake()
        return answer

def show(what):
    print(f"{what:34} Ana {s3.rows['Ana']}  Bruno {s7.rows['Bruno']:3}  together {s3.rows['Ana'] + s7.rows['Bruno']}")

how = sys.argv[1] if len(sys.argv) > 1 else "early"
if how not in ("early", "impatient", "register"):
    sys.exit("early, impatient or register?")
s3 = (EarlyShard if how == "early" else SafeShard)("shard 3", {"Ana": 500})
s7, c = SafeShard("shard 7", {"Bruno": 50}), SafeCoordinator()
work = [(s3, "Ana", -100), (s7, "Bruno", +100)]
if how == "early":
    print("C says:", c.transfer("T1", work))
else:
    for shard, row, change in work:
        shard.prepare("T1", row, change)
    c.register.append("T1")                        # C writes its line ...
    s7.finish("T1", "commit")                      # ... tells shard 7, and falls silent
    show("shard 3 has heard nothing yet:")
    if how == "impatient":
        s3.finish("T1", "abort")                   # "it surely hasn't happened"
    else:
        c = SafeCoordinator()                      # a new C, and nobody kept a copy of the register
    for tx in list(s3.ready):
        s3.finish(tx, c.ask(tx))
show("at the end:")
print("lost or made out of nothing:", s3.rows["Ana"] + s7.rows["Bruno"] - 550)
