# Step 2: a clock, a network and timers. Five servers find a leader on their own.
import heapq
import random
import step1

ONE_WAY, FLUSH, BEAT = 0.3, 0.9, 50                   # ms, the values of the reference cluster


class Net:
    """A clock that jumps from event to event, and links that can be cut."""
    def __init__(self, seed=1, quiet=False):
        self.now, self.queue, self.count, self.quiet = 0.0, [], 0, quiet
        self.rng, self.servers, self.broken = random.Random(seed), {}, set()

    def at(self, ms, call, *args):                    # do it in so many ms
        self.count += 1
        heapq.heappush(self.queue, (self.now + ms, self.count, call, args))

    def run(self, until):
        while self.queue[0][0] <= until:
            self.now, _, call, args = heapq.heappop(self.queue)
            call(*args)
        self.now = until

    def send(self, src, dst, kind, *fields):
        if (src, dst) not in self.broken:
            self.at(ONE_WAY, getattr(self.servers[dst], "on_" + kind), src, *fields)

    def cut(self, name, *others):
        self.broken |= {(name, other) for other in others} | {(other, name) for other in others}

    def heal(self):
        self.broken.clear()

    def say(self, text):
        if not self.quiet:
            print(f"{self.now:6.1f}  {text}")


class Server(step1.Server):
    def __init__(self, name, net):
        super().__init__(name)
        self.net, self.role, self.votes, self.timer = net, "follower", set(), 0
        net.servers[name] = self
        self.wait()

    def wait(self, ms=None):                          # a new timer. The old one no longer counts
        self.timer += 1
        self.net.at(ms or self.net.rng.uniform(150, 300), self.on_timeout, self.timer)

    def tell_all(self, kind, *fields):
        for other in self.net.servers:
            if other != self.name:
                self.net.send(self.name, other, kind, *fields)

    def see(self, term):                              # whoever sees a higher term, follows
        if term > self.term:
            self.term, self.voted_for = term, None
            if self.role == "leader":
                self.net.say(f"{self.name} sees term {term} and steps down")
                self.wait()
            self.role = "follower"

    def on_timeout(self, timer):
        if timer == self.timer and self.role != "leader":
            self.role, self.term, self.voted_for = "candidate", self.term + 1, self.name
            self.votes = {self.name}
            self.net.say(f"{self.name} hears no leader, asks in term {self.term} with {self.last()}")
            self.wait()
            self.net.at(FLUSH, self.tell_all, "ask", self.term, self.last())

    def on_ask(self, src, term, last):
        self.see(term)
        yes = self.vote(term, src, last)              # the rule of step 1
        self.net.say(f"  {self.name} says {'yes' if yes else 'no'} to {src}")
        if yes:
            self.wait()                               # only a yes restarts the timer
        self.net.at(FLUSH, self.net.send, self.name, src, "vote", self.term, yes)

    def on_vote(self, src, term, yes):
        self.see(term)
        if yes and self.role == "candidate" and term == self.term:
            self.votes.add(src)
            if len(self.votes) > len(self.net.servers) // 2:
                self.net.say(f"{self.name} leads term {term}, votes from {' '.join(sorted(self.votes))}")
                self.lead()

    def lead(self):
        self.role = "leader"
        self.beat(self.term)

    def beat(self, term):                             # "I'm still here", every 50 ms
        if self.role == "leader" and term == self.term:
            self.tell_all("append", term)
            self.net.at(BEAT, self.beat, term)

    def on_append(self, src, term):
        self.see(term)
        if term == self.term:
            self.role = "follower"
            self.wait()


if __name__ == "__main__":
    net = Net(seed=1)
    for name in ("S1", "S2", "S3", "S4", "S5"):
        Server(name, net)
    net.run(1000)
    print("roles after a second:", {s.name: s.role for s in net.servers.values()})
