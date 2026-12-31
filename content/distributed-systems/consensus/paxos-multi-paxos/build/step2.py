# Step 2: a clock, a network and a crash. Times in ms: 0.3 for each way, 0.9 to store safely. Run: python3 step2.py
import heapq
from step1 import Acceptor, pick

WAY, FLUSH = 0.3, 0.9


class World:
    def __init__(self):
        self.now, self.todo, self.count, self.dead = 0.0, [], 0, set()

    def after(self, wait, action, *args):
        self.count += 1                          # keeps events of the same moment in their order
        heapq.heappush(self.todo, (round(self.now + wait, 3), self.count, action, args))

    def run(self):
        while self.todo:
            self.now, _, action, args = heapq.heappop(self.todo)
            action(*args)

    def log(self, who, text):
        print(f"{self.now:5.1f}  {who:3} {text}")


class Proposer:
    def __init__(self, world, name, wish, servers):
        self.w, self.name, self.wish, self.servers = world, name, wish, servers

    def start(self, n, ask, late=()):
        self.n, self.promises, self.noted, self.late = n, [], [], late
        self.ask, self.value = ask, None
        self.w.log(self.name, f"prepare({n}) to {', '.join(a.name for a in ask)}")
        for a in ask:
            self.w.after(WAY, self.deliver, a, a.prepare, (n,), self.on_promise)

    def deliver(self, a, method, args, back):    # the acceptor decides, stores it, and only then answers
        reply = method(*args)
        if reply[0] == "no":
            self.w.log(a.name, f"refuses {self.name}'s number {args[0]}: promised {a.promised}")
            return self.w.after(WAY, back, a, reply)
        self.w.after(FLUSH, self.stored, a, (a.promised, a.ballot, a.value), reply, back)

    def stored(self, a, fields, reply, back):
        value = f"{fields[2]} under {fields[1]}" if fields[2] else "nothing"
        self.w.log(a.name, f"on disk: promised {fields[0]}, accepted {value}")
        on_disk[a.name] = fields
        same = [n for n, f in on_disk.items() if f[1] == fields[1] and f[2]]
        if reply[0] == "accepted" and len(same) == 3:
            self.w.log("", f"--> {fields[2]} is chosen: {', '.join(sorted(same))} have accepted number {fields[1]}")
        self.w.after(WAY, back, a, reply)

    def on_promise(self, a, reply):
        if self.name in self.w.dead or self.value or reply[0] == "no":
            return
        self.promises.append(reply)
        if len(self.promises) == 3:
            self.value = pick(self.promises, self.wish)
            why = "nobody has accepted anything, so my own" if self.value == self.wish else f"not my {self.wish}"
            self.w.log(self.name, f"three promises. accept({self.n}, {self.value}): {why}")
            for s in self.ask + list(self.late):
                self.w.after(5.9 if s in self.late else WAY, self.deliver, s, s.accept, (self.n, self.value), self.on_noted)

    def on_noted(self, a, reply):
        if self.name not in self.w.dead and reply[0] == "accepted":
            self.noted.append(a.name)
            if len(self.noted) == 3:
                self.w.log(self.name, f"three have accepted {self.value}. Now I know it")


def crash(world, name):
    world.dead.add(name)
    world.log(name, "crashes")


if __name__ == "__main__":
    on_disk = {}
    w = World()
    s = [Acceptor(f"S{i}") for i in range(1, 6)]
    p1, p2 = Proposer(w, "P1", "T1", s), Proposer(w, "P2", "T2", s)
    w.after(0.0, p1.start, 1, s[:3], [s[3]])     # P1's packet to S4 is late: it arrives after 5.9 ms
    w.after(2.6, crash, w, "P1")
    w.after(4.0, p2.start, 2, s[2:])
    w.run()
    assert {f[2] for f in on_disk.values()} == {"T1"}
