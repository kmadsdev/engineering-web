# Exercise 3: any 1 of 2 is enough. The leader dies at 3.0 ms. Which follower becomes the new leader?
from step1 import Follower, World
from step3 import CountingLeader

def play():
    world = World()
    f1, f3 = Follower(world, "F1", flush=12), Follower(world, "F3")      # F1's disk is slow today
    leader = CountingLeader(world, [f1, f3], need=1)
    leader.commit("T1", "on")
    world.after(3.0, leader.die)
    world.run(3.0)
    return leader, {f.name: list(f.disk) for f in (f1, f3)}

if __name__ == "__main__":
    leader, disks = play()
    print("told yes:", list(leader.told), " on the disks:", disks)
    print("the first one that answers, F1:", "T1 is lost" if "T1" not in disks["F1"] else "fine")
    best = max(disks, key=lambda name: len(disks[name]))
    print(f"the one with the longest log, {best}:", "fine" if "T1" in disks[best] else "T1 is lost")
    assert best == "F3" and disks == {"F1": [], "F3": ["T1"]}
