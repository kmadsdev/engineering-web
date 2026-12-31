# Step 1: a leader, a follower, and the moments at which a client can get its "yes". A clock of our own, in ms.
import heapq

FLUSH, WAY = 0.9, 0.3                          # one flush, one way over the network

class World:
    def __init__(self): self.now, self.todo, self.n = 0.0, [], 0
    def after(self, ms, what, *args):
        self.n += 1                            # what is planned first comes first, if two times are equal
        heapq.heappush(self.todo, (round(self.now + ms, 3), self.n, what, args))
    def run(self, until=10_000):
        while self.todo and self.todo[0][0] <= until:
            self.now, _, what, args = heapq.heappop(self.todo)
            what(*args)
        self.now = until

class Follower:
    def __init__(self, world, name="F1", way=WAY, flush=FLUSH):
        self.world, self.name, self.way, self.flush = world, name, way, flush
        self.memory, self.disk, self.alive = [], [], True
    def receive(self, tx, leader):
        if not self.alive: return
        self.memory.append(tx)
        self.world.after(self.way, leader.heard, tx, self.name, "remote_write")
        self.world.after(self.flush, self.flushed, tx, leader)
    def flushed(self, tx, leader):
        if not self.alive: return
        self.disk.append(tx)
        self.world.after(self.way, leader.heard, tx, self.name, "on")

class Leader:
    def __init__(self, world, followers):
        self.world, self.followers = world, followers
        self.disk, self.told, self.waiting, self.alive = [], {}, {}, True
    def commit(self, tx, level):
        self.waiting[tx] = level
        self.world.after(FLUSH, self.flushed, tx)
    def flushed(self, tx):
        if not self.alive: return
        self.disk.append(tx)
        for f in self.followers: self.send(tx, f)
        self.heard(tx, "L", "local")
    def send(self, tx, f): self.world.after(f.way, f.receive, tx, self)
    def heard(self, tx, who, what):            # somebody has T1: is that what its client waits for?
        if self.alive and self.waiting.get(tx) == what: self.yes(tx)
    def yes(self, tx):
        del self.waiting[tx]
        self.told[tx] = self.world.now

if __name__ == "__main__":
    for level, way, name in (("local", 0.3, "nobody else"), ("remote_write", 0.3, "F1's memory"), ("on", 0.3, "F1's disk"), ("on", 45, "F2's disk")):
        world = World()
        leader = Leader(world, [Follower(world, way=way)])
        leader.commit("T1", level)
        world.run()
        print(f"{level:<13} waits for {name:<12} yes after {leader.told['T1']:5.1f} ms")
    assert leader.told["T1"] == 91.8 == round(0.9 + 45 + 0.9 + 45, 1)
