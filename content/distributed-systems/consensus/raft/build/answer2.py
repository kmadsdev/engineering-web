# Exercise 2: Ana's app got no answer and sends the same command again.
import step3


class Server(step3.Server):
    def __init__(self, name, net):
        super().__init__(name, net)
        self.done = set()                             # part of the state, the same on every server

    def apply(self, command):
        if "#" in command:
            command, order = command.split(" #")
            if order in self.done:
                return
            self.done.add(order)
        super().apply(command)


for kind, command in ((step3.Server, "ana -100"), (Server, "ana -100 #T1")):
    net, s = step3.cluster(quiet=True, kind=kind)
    s[0].propose(command)
    net.run(10)
    s[0].propose(command)
    net.run(60)
    print(f"{command!r} sent twice: {len(s[2].log) - 81} entries, Ana has {s[2].accounts['ana']}")
