# Exercise 2: Bruno looks at 0.95 ms, the leader's building dies at 1.0. May he see a commit that isn't confirmed yet?
from step1 import Follower, World
from step2 import DyingLeader

class Shown(DyingLeader):
    def __init__(self, world, followers, early):
        super().__init__(world, followers)
        self.early = early
    def read(self): return [tx for tx in self.disk if self.early or tx in self.told]

def play(early):
    world, seen = World(), []
    f1 = Follower(world)
    leader = Shown(world, [f1], early)
    leader.commit("T1", "on")
    world.after(0.95, lambda: seen.extend(leader.read()))
    world.after(1.0, leader.die)
    world.run()
    return seen, f1.disk

if __name__ == "__main__":
    for early in (True, False):
        seen, left = play(early)
        print(f"shown {'after the own flush' if early else 'after the yes':<20} Bruno saw {seen}, the new leader has {left}")
    assert play(True) == (["T1"], []) and play(False) == ([], [])
