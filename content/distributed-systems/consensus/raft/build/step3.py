# Step 3: the log. An entry counts as soon as a majority has it.
import step2
from step2 import FLUSH, BEAT, Net


class Server(step2.Server):
    def __init__(self, name, net):
        super().__init__(name, net)
        self.commit, self.accounts = 80, {"ana": 500, "paul": 200}

    def lead(self):
        self.next = {s: len(self.log) for s in self.net.servers}     # what to send next
        self.match = {s: 0 for s in self.net.servers}                # what each one has
        self.propose("no-op")                         # an entry of its own term comes first
        self.role = "leader"
        self.net.at(BEAT, self.beat, self.term)

    def propose(self, command):
        self.log.append((self.term, command))
        self.net.say(f"{self.name} appends {self.last()} {command!r}")
        for other in self.net.servers:
            self.send_log(other)
        self.net.at(FLUSH, self.saved, self.name, len(self.log) - 1, self.term)

    def send_log(self, to):
        if to != self.name:
            prev = self.next[to] - 1
            self.net.send(self.name, to, "append", self.term, prev, self.log[prev][0],
                          self.log[prev + 1:], self.commit)

    def beat(self, term):
        if self.role == "leader" and term == self.term:
            for other in self.net.servers:
                self.send_log(other)
            self.net.at(BEAT, self.beat, term)

    def on_append(self, src, term, prev, prev_term, entries, commit):
        super().on_append(src, term)                  # step 2: a leader is there
        if term < self.term:
            return self.net.send(self.name, src, "appended", self.term, False, 0)
        if prev >= len(self.log) or self.log[prev][0] != prev_term:
            assert prev > self.commit, "the leader lacks an entry that is committed here"
            return self.net.send(self.name, src, "appended", term, False, self.commit)
        for i, entry in enumerate(entries, prev + 1):
            if i < len(self.log) and self.log[i][0] != entry[0]:
                self.net.say(f"{self.name} crosses out {self.log[i]} at {i}")
                del self.log[i:]
            if i == len(self.log):
                self.log.append(entry)
        have = prev + len(entries)
        self.learn(min(commit, have))
        self.net.at(FLUSH if entries else 0, self.net.send, self.name, src, "appended", term, True, have)

    def on_appended(self, src, term, yes, have):
        self.see(term)
        if yes:
            self.saved(src, have, term)
        elif self.role == "leader" and term == self.term:
            self.next[src] = have + 1                 # go back to what it's sure of
            self.send_log(src)

    def saved(self, who, index, term):
        if self.role == "leader" and term == self.term:
            self.match[who] = max(self.match[who], index)
            self.next[who] = max(self.next[who], index + 1)
            half = len(self.match) // 2
            safe = sorted(self.match.values(), reverse=True)[half]    # a majority has it
            if self.log[safe][0] == self.term:        # count copies of the own term only
                self.learn(safe)

    def learn(self, index):
        while self.commit < index:
            self.commit += 1
            self.apply(self.log[self.commit][1])
            if self.role == "leader":
                self.net.say(f"{self.name}: entry {self.commit} is committed")

    def apply(self, command):
        if command != "no-op":
            who, amount = command.split()
            self.accounts[who] += int(amount)


def cluster(n=5, seed=1, quiet=False, kind=Server):
    net = Net(seed, quiet)
    s = [kind(f"S{i + 1}", net) for i in range(n)]
    s[0].role, s[0].next, s[0].match = "leader", dict.fromkeys(net.servers, 81), dict.fromkeys(net.servers, 80)
    net.at(BEAT, s[0].beat, 7)                        # S1 leads term 7
    return net, s


def show(net):
    for s in net.servers.values():
        tail = "  ".join(f"{i}:({t}, {c})" for i, (t, c) in enumerate(s.log) if i > 80)
        print(f"        {s.name} term {s.term} {s.role:9} commit {s.commit}  {tail}")


if __name__ == "__main__":
    net, s = cluster()
    s[0].propose("ana -100")
    net.run(60)
    show(net)
