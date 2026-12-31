# Exercise 2: a copy that hasn't asked for a second is taken off the list. With fewer than two on the list nothing new is accepted.
import tempfile, threading, time
from step1 import sheet
from step3 import NO, Line
from step5 import Reader
from step6 import Copy, Leader


class List(Leader):
    def __init__(self, home, silence=1.0, least=2):
        self.last, self.silence, self.least = {}, silence, least
        super().__init__(home)
        self.last = dict.fromkeys(self.has, time.monotonic())             # both begin on the list

    def limit(self, n):
        now = time.monotonic()
        on = [self.has[c] for c in self.has if now - self.last[c] < self.silence]
        if len(on) + 1 >= self.least:
            self.high = max(self.high, min([self.folders[n].next, *on]))  # it never goes back: what was shown stays shown
        return self.high

    high = 0

    def fetch(self, n, number, wait, who):
        if who in self.has:                                               # a reader is no copy
            self.last[who] = time.monotonic()
        return super().fetch(n, number, wait, who)

    def put(self, n, wait, raw):
        now = time.monotonic()
        if 1 + sum(now - t < self.silence for t in self.last.values()) < self.least:
            return NO, -1, b"refused, nothing was written: too few copies"
        end = now + wait / 1000
        answer = threading.Thread(target=self.nudge, args=(n, end), daemon=True)
        answer.start()
        return super().put(n, wait, raw)

    def nudge(self, n, end):                                              # time passes without a message: look again
        while time.monotonic() < end:
            time.sleep(0.1)
            with self.news[n]:
                self.news[n].notify_all()


with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b, tempfile.TemporaryDirectory() as c:
    jarle = List(a)
    island, lighthouse = Copy(jarle.port, b"island", b), Copy(jarle.port, b"lighthouse", c)
    post = Line(jarle.port)
    print("three on the list:", post.ask(b"P", 17, wait=20000, raw=sheet(["gull"]))[0])
    lighthouse.stop()
    print("the lighthouse sleeps, a second later it's off the list:", post.ask(b"P", 17, wait=20000, raw=sheet(["tern"]))[0])
    island.stop()
    time.sleep(1.2)
    try:
        post.ask(b"P", 17, wait=2000, raw=sheet(["crane"]))
    except ValueError as no:
        print("the island too:", no)
    print("birds in Jarle's folder:", jarle.folders[17].next, "- and Mr. Wendell still gets", Reader(jarle.port, "Mr. Wendell").fetch())
