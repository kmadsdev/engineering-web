# Step 2: the leader's building dies, at every moment once. What was the client told, and what's left of T1?
from step1 import FLUSH, Follower, Leader, World

class DyingLeader(Leader):
    def send(self, tx, f):                     # the first half of the way lies in the leader's own building
        def gone_out():
            if self.alive: self.world.after(f.way / 2, f.receive, tx, self)
        self.world.after(f.way / 2, gone_out)
    def die(self): self.alive = False

def play(level, dies, restart=False):
    """The leader never comes back. With restart, F1 loses its memory at the same moment."""
    world = World()
    f1 = Follower(world)
    leader = DyingLeader(world, [f1])
    world.after(dies, leader.die)              # planned first, so at equal times the crash wins
    if restart: world.after(dies, lambda: (f1.memory.clear(), setattr(f1, "alive", False)))
    leader.commit("T1", level)
    world.run()
    return "T1" in leader.told, "T1" in f1.disk

WORDS = {(True, True): "yes, kept", (True, False): "YES, GONE", (False, True): "silence, kept", (False, False): "silence, gone"}

if __name__ == "__main__":
    for restart in (False, True):
        print("The leader dies" + (", and F1 loses power with it" if restart else ""))
        print(f"{'at ms':>6}  " + "".join(f"{level:<16}" for level in ("local", "remote_write", "on")))
        for dies in (0.5, 1.0, 1.1, 1.3, 1.8, 2.2, 2.6):
            print(f"{dies:>6}  " + "".join(f"{WORDS[play(level, dies, restart)]:<16}" for level in ("local", "remote_write", "on")).rstrip())
        print()
    every = [n / 100 for n in range(0, 400)]   # and now every hundredth of a millisecond
    for restart in (False, True):
        for level in ("local", "remote_write", "on"):
            bad = [t for t in every if play(level, t, restart) == (True, False)]
            print(f"{'both die' if restart else 'leader dies':<12} {level:<13} a broken yes " +
                  (f"from {bad[0]:.2f} to {bad[-1]:.2f} ms" if bad else "never"))
            assert level != "on" or not bad
