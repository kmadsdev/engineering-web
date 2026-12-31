# Break it 1: somebody deletes the flush. Which test notices?
from step1 import Disk, Voter
from step2 import leaders
from step3 import Careful

class NoFlush(Voter):
    def ask(self, term, who, say):
        if self.head.get(term, who) != who:
            say("no")
            return
        self.head[term] = who;            yield "remember"
        self.disk.write((term, who));     yield "write"
        say("yes");                       yield "say yes"

def kill_9(self):                              # the process dies. The kernel writes its cache out later
    self.flush()
Disk.kill_9 = kill_9

print(f"{'':17}{'kill -9':>10}{'power cut':>12}")
found = {}
for name, voter, steps in (("say, then write", Voter, 4), ("write, no flush", NoFlush, 3), ("write, flush, say", Careful, 4)):
    for crash in ("kill_9", "power_cut"):
        found[name, crash] = sum(len(leaders(voter, stop, crash)[1]) > 1 for stop in range(steps + 1))
    print(f"{name:17}{found[name, 'kill_9']:>10}{found[name, 'power_cut']:>12}")
print("stops with two leaders in term 8")
assert found["write, no flush", "kill_9"] == 0 and found["write, no flush", "power_cut"] == 1
