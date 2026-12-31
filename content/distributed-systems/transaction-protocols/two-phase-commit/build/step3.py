# Step 3: kill each of the three at every step, wake them up again, and look whether both or neither
# has happened. Run: python3 step3.py
from step2 import Shard, Coordinator

class Dead(Exception):
    pass

class Crash:                                       # counts the steps of one run, and kills at one of them
    def __init__(self, victim, at):
        self.victim, self.at, self.step, self.where = victim, at, 0, None

    def here(self, who, what):                     # called between any two steps of `who`
        if who == self.victim:
            self.step += 1
            if self.step >= self.at:               # dead, and it stays dead until somebody wakes it
                self.where = self.where or what
                raise Dead(who)

class SafeShard(Shard):
    crash = Crash(None, 0)

    def prepare(self, tx, row, change):
        self.crash.here(self.name, "before its promise")
        answer = super().prepare(tx, row, change)
        self.crash.here(self.name, "after its promise")
        return answer

    def finish(self, tx, word):
        self.crash.here(self.name, "before the decision")
        done = super().finish(tx, word)
        self.crash.here(self.name, "after the decision")
        return done

    def wake(self):                                # read the disk from the top
        super().wake()
        for entry in self.log:
            if entry[0] == "prepared":
                _, tx, row, change = entry
                self.ready[tx], self.locks[row] = (row, change), tx
            else:
                word, tx = entry
                self.over.add(tx)
                if tx in self.ready:               # a no can stand there without a promise before it
                    row, change = self.ready.pop(tx)
                    self.rows[row] += change if word == "commit" else 0
                    del self.locks[row]

class SafeCoordinator(Coordinator):
    crash = Crash(None, 0)

    def __init__(self):
        super().__init__()
        self.open = set()                          # memory: still counting the votes

    def transfer(self, tx, work):
        if tx in self.register:
            return "commit"
        self.open.add(tx)
        votes = []
        for shard, row, change in work:
            self.crash.here("C", "before question %d" % (len(votes) + 1))
            try:
                votes.append(shard.prepare(tx, row, change))
            except Dead:
                votes.append("silence")            # no answer counts as no
        self.crash.here("C", "with all votes, no line yet")
        word = "commit" if votes == ["yes"] * len(work) else "abort"
        if word == "commit":
            self.register.append(tx)
        self.open.discard(tx)
        for shard, _, _ in work:
            self.crash.here("C", "with its line, before word to " + shard.name)
            try:
                shard.finish(tx, word)
            except Dead:
                pass                               # it will ask when it's back
        return word

    def ask(self, tx):                             # a shard that has promised wants to know
        if tx in self.register:
            return "commit"
        return "wait" if tx in self.open else "abort"      # no line, and nobody is counting: it never happened

def run(victim, at):
    crash = SafeShard.crash = SafeCoordinator.crash = Crash(victim, at)
    s3, s7 = SafeShard("shard 3", {"Ana": 500}), SafeShard("shard 7", {"Bruno": 50})
    c = SafeCoordinator()
    try:
        c.transfer("T1", [(s3, "Ana", -100), (s7, "Bruno", +100)])
    except Dead:
        c.open.clear()                             # C's memory is gone, its register isn't
    SafeShard.crash = Crash(None, 0)
    if victim in ("shard 3", "shard 7"):
        (s3 if victim == "shard 3" else s7).wake()
    stuck = [s.name for s in (s3, s7) if s.ready]
    for s in (s3, s7):
        for tx in list(s.ready):
            word = c.ask(tx)
            if word != "wait":
                s.finish(tx, word)
    ana, bruno = s3.rows["Ana"], s7.rows["Bruno"]
    assert (ana, bruno) in ((400, 150), (500, 50)) and not s3.locks and not s7.locks
    assert (ana == 400) == ("T1" in c.register)
    return crash.where, stuck, ana, bruno

if __name__ == "__main__":
    print(f"{'who dies':8} {'when':42} {'stuck until C answers':21}  Ana  Bruno")
    for victim in ("C", "shard 3", "shard 7"):
        for at in range(1, 9):
            where, stuck, ana, bruno = run(victim, at)
            if where:
                print(f"{victim:8} {where:42} {' and '.join(stuck) or '-':21}  {ana}  {bruno:5}")
