# Exercise 3: PreVote. Three servers, S1 leads, and one link is broken.
import step3


class Server(step3.Server):
    heard = 0.0

    def on_append(self, src, term, *rest):
        if term >= self.term:
            self.heard = self.net.now                 # a leader has called
        super().on_append(src, term, *rest)

    def on_timeout(self, timer):
        if timer == self.timer and self.role != "leader":
            self.maybe = {self.name}                  # ask first, and leave the term alone
            self.wait()
            self.tell_all("preask", self.term + 1, self.last())

    def on_preask(self, src, term, last):
        quiet = self.role != "leader" and self.net.now - self.heard >= 150
        if quiet and term > self.term and last >= self.last():
            self.net.send(self.name, src, "preyes", term)

    def on_preyes(self, src, term):
        if self.role != "leader" and term == self.term + 1:
            self.maybe.add(src)
            if len(self.maybe) > len(self.net.servers) // 2:
                super().on_timeout(self.timer)        # now the real election


def six_minutes(kind, *broken):
    leaders = []

    class Counted(kind):
        def lead(self):
            leaders.append(self.name)
            super().lead()

    net, s = step3.cluster(3, quiet=True, kind=Counted)
    net.broken |= set(broken)
    net.run(360_000)
    return len(leaders), max(x.term for x in s)


if __name__ == "__main__":
    for what, broken in (("S1 and S3 don't hear each other", [("S1", "S3"), ("S3", "S1")]),
                         ("S3 can speak but hears nobody", [("S1", "S3"), ("S2", "S3")])):
        for name, kind in (("plain Raft", step3.Server), ("PreVote", Server)):
            print("%s, %-10s %5d new leaders in 6 minutes, highest term %d" % (what, name, *six_minutes(kind, *broken)))
