# Exercise 1: a shard that only reads. It checks that Bruno's account isn't closed, promises nothing and
# is never called again. Run: python3 ex1.py
from step2 import Shard, Coordinator

class CountingShard(Shard):
    calls = flushes = 0

    def prepare(self, tx, row, change):
        CountingShard.calls += 1
        if change == 0:                            # nothing to undo, nothing to redo
            return "read" if row in self.rows and row not in self.locks else "no"
        CountingShard.flushes += 1
        return super().prepare(tx, row, change)

    def finish(self, tx, word):
        CountingShard.calls += 1
        CountingShard.flushes += tx in self.ready
        return super().finish(tx, word)

class ShortCoordinator(Coordinator):
    def transfer(self, tx, work):
        votes = [(shard, shard.prepare(tx, row, change)) for shard, row, change in work]
        word = "abort" if any(vote == "no" for _, vote in votes) else "commit"
        bound = [shard for shard, vote in votes if vote == "yes"]
        if word == "commit" and bound:
            self.register.append(tx)
            CountingShard.flushes += 1
        for shard in bound:
            shard.finish(tx, word)
        return word

for note, change in (("writes a line of its own", 1), ("only reads", 0)):
    CountingShard.calls = CountingShard.flushes = 0
    s3, s7, s9 = CountingShard("3", {"Ana": 500}), CountingShard("7", {"Bruno": 50}), CountingShard("9", {"open": 1})
    word = ShortCoordinator().transfer("T1", [(s3, "Ana", -100), (s7, "Bruno", 100), (s9, "open", change)])
    print(f"shard 9 {note:25} {word}, {2 * CountingShard.calls} messages, {CountingShard.flushes} flushes")
