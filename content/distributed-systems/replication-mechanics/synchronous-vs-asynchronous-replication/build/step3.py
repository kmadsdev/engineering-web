# Step 3: two followers in two other buildings. The leader waits for any one of them, or for all.
from step1 import Follower, World
from step2 import DyingLeader

class CountingLeader(DyingLeader):
    def __init__(self, world, followers, need):
        super().__init__(world, followers)
        self.need, self.have = need, {}
    def heard(self, tx, who, what):
        if what != "on" or not self.alive: return
        self.have.setdefault(tx, set()).add(who)            # a set: the same follower counts once
        if len(self.have[tx]) >= self.need and tx in self.waiting: self.yes(tx)

def play(need, f3_flush=0.9, f3_alive=True):
    world = World()
    f1, f3 = Follower(world, "F1"), Follower(world, "F3", flush=f3_flush)
    f3.alive = f3_alive
    leader = CountingLeader(world, [f1, f3], need)
    leader.commit("T1", "on")
    world.run()
    return f"yes after {leader.told['T1']:.1f} ms" if "T1" in leader.told else "waits for ever"

if __name__ == "__main__":
    print(f"{'':<26}{'any 1 of 2':<22}all 2")
    for words, how in (("both are well", {}), ("F3 needs 12 ms to flush", {"f3_flush": 12}), ("F3 is dead", {"f3_alive": False})):
        print(f"{words:<26}{play(1, **how):<22}{play(2, **how)}")
