# The loop against five rules, and five loops that each break one of them.
# Run: python3 rules.py
import socket
from step1 import Loop
from step2 import TimerLoop
from step3 import READ, SocketLoop


def next_round(loop):
    seen = []

    def again(left):
        seen.append("again")
        if left:
            loop.soon(again, left - 1)
    loop.soon(again, 3)
    loop.soon(lambda: loop.later(0, seen.append, "timer"))
    loop.run()
    return seen, ["again", "again", "timer", "again", "again"]


def same_time(loop):
    seen, clock = [], loop.now()
    loop.now = lambda: clock                  # the clock stands still, so all three are due at once
    for name in "abc":
        loop.later(0, seen.append, name)
    loop.run()
    return seen, ["a", "b", "c"]


def canceled(loop):
    seen = []
    loop.later(0.001, seen.append, "kept")
    loop.later(0.001, seen.append, "canceled").cancel()
    loop.run()
    return seen, ["kept"]


def closed_in_round(loop):
    seen, pairs = [], [socket.socketpair() for _ in range(2)]
    ours = [ours for ours, _ in pairs]

    def read(sock):                           # whoever comes first closes both boards
        seen.append(sock.recv(10))            # on a closed socket this raises an error
        for one in ours:
            loop.unwatch(one)
            one.close()
    for one, theirs in pairs:
        theirs.send(b"move")                  # both have a hand up before the round begins
        loop.watch(one, READ, read)
    loop.failures = seen
    loop.run()
    for _, theirs in pairs:
        theirs.close()
    return seen, [b"move"]


def raises(loop):
    seen = []
    loop.soon(int, "no number")
    loop.soon(seen.append, "still running")
    try:
        loop.run()
    except ValueError:
        seen.append("the loop is dead")
    return seen, ["still running"]


class Endless(SocketLoop):                    # empties the queue instead of taking those who stand in it
    def run_round(self):
        while self.ready:
            super().run_round()


class Backwards(SocketLoop):                  # numbers the timers the wrong way round
    def __init__(self):
        super().__init__()
        self.numbers = iter(range(1000, 0, -1))


class Deaf(SocketLoop):                       # doesn't look whether an entry was canceled
    def run_round(self):
        for entry in self.ready:
            entry.canceled = False
        super().run_round()

    def collect(self):
        for _, _, entry in self.timers:
            entry.canceled = False
        super().collect()


class Forgetful(SocketLoop):                  # forgets the socket, but not its place in the queue
    def unwatch(self, sock):
        if sock in self.selector.get_map():
            self.selector.unregister(sock)

    def run_round(self):
        for _ in range(len(self.ready)):
            entry = self.ready.popleft()
            try:
                entry.job(*entry.args)
            except OSError:
                self.failures.append("read from a closed socket")


class Fragile(SocketLoop):                    # lets an error through
    def run_round(self):
        for _ in range(len(self.ready)):
            entry = self.ready.popleft()
            entry.job(*entry.args)


RULES = [("a new callback runs in the next round", next_round, Endless),
         ("same time, same order", same_time, Backwards),
         ("a canceled timer stays silent", canceled, Deaf),
         ("a socket closed in the round stays silent", closed_in_round, Forgetful),
         ("an error doesn't end the loop", raises, Fragile)]

if __name__ == "__main__":
    import contextlib
    import io
    for name, rule, broken in RULES:
        with contextlib.redirect_stdout(io.StringIO()):       # step 1 prints the error of rule 5
            good, wanted = rule(SocketLoop())
            bad, _ = rule(broken())
        assert good == wanted, (name, good)
        assert bad != wanted, (name, "the broken loop passes too")
        print(f"{name:42} holds. Broken on purpose, {broken.__name__} gives {bad}")
