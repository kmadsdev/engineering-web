# Step 4: the leader waits for F1, but only for so long. Then it goes on alone, and an alarm has to say so.
import sys
from step1 import Follower, World
from step2 import DyingLeader

LIMIT = 500                                    # ms of patience, as GitHub set it
ALARM = 60_000                                 # ring when the waiting has been off for a minute

class ImpatientLeader(DyingLeader):
    def __init__(self, world, followers):
        super().__init__(world, followers)
        self.status, self.alone, self.log, self.since = "ON", [], [], None
    def say(self, words): self.log.append(f"{self.world.now / 1000:8.1f} s  {words}")
    def flushed(self, tx):
        super().flushed(tx)
        if not self.alive: return
        if self.status == "OFF": self.go_alone(tx)
        else: self.world.after(LIMIT, self.patience_ends, tx)
    def patience_ends(self, tx):
        if not self.alive or tx not in self.waiting: return
        if self.status == "ON":
            self.status, self.since = "OFF", self.world.now
            self.say(f"nobody answered for {tx}: status OFF, going on alone")
            self.world.after(ALARM, self.look, self.since)
        self.go_alone(tx)
    def go_alone(self, tx):
        if tx in self.waiting:
            self.alone.append(tx)
            self.yes(tx)
    def look(self, since):                     # the part that the camera didn't have
        if self.alive and self.since == since: self.say(f"ALARM: {len(self.alone)} commits have only one copy")
    def back(self, f):                         # F1 is back: it gets what it missed, and only then counts again
        f.alive = True
        missing = [tx for tx in self.disk if tx not in f.disk]
        f.memory, f.disk = list(self.disk), list(self.disk)
        self.alone, self.status, self.since = [], "ON", None
        self.say(f"F1 is back and got {len(missing)} commits: status ON")

def night(comes_back=True, dies=None):
    """One commit every second for five minutes. F1 falls asleep after 9.5 s."""
    world = World()
    f1 = Follower(world)
    leader = ImpatientLeader(world, [f1])
    for n in range(300): world.after(n * 1000, leader.commit, f"T{n}", "on")
    world.after(9_500, setattr, f1, "alive", False)
    if comes_back: world.after(200_500, leader.back, f1)
    if dies: world.after(dies, leader.die)
    world.run(320_000)
    return leader, f1

if __name__ == "__main__":
    dies = 150_500 if "crash" in sys.argv else None
    leader, f1 = night(dies=dies, comes_back=not dies)
    print("\n".join(leader.log))
    gone = [tx for tx in leader.told if tx not in f1.disk]
    if dies: print(f"   150.5 s  the leader is gone. {len(leader.told)} clients have a yes, {len(gone)} of them for nothing")
    assert bool(gone) == bool(dies)
