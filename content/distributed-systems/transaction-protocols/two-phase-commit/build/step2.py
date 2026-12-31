# Step 2: ask first, then decide. A shard that says yes writes it down, locks the row and gives up the
# right to say no. The coordinator's line is the moment of the commit. Run: python3 step2.py
class Shard:
    def __init__(self, name, rows):
        self.name, self.start = name, dict(rows)
        self.log = []                              # the disk: what stands here survives a crash
        self.wake()

    def wake(self):                                # the memory: empty after a crash
        self.rows, self.locks, self.ready, self.over = dict(self.start), {}, {}, set()

    def prepare(self, tx, row, change):            # phase 1: can you, and do you promise?
        if tx in self.ready:                       # the same question again, or a second, different one
            return "yes" if self.ready[tx] == (row, change) else "no"
        if tx in self.over:
            return "no"                            # a question that comes after the end
        if row not in self.rows or row in self.locks or self.rows[row] + change < 0:
            return "no"
        self.log.append(("prepared", tx, row, change))     # first write, then speak
        self.locks[row] = tx
        self.ready[tx] = (row, change)
        return "yes"

    def finish(self, tx, word):                    # phase 2: "commit" or "abort"
        if tx in self.ready:
            row, change = self.ready.pop(tx)
            self.log.append((word, tx))
            if word == "commit":
                self.rows[row] += change
            del self.locks[row]
        self.over.add(tx)
        return "done"                              # also for a word that comes twice

class Coordinator:
    def __init__(self):
        self.register = []                         # its disk

    def transfer(self, tx, work):                  # work: [(shard, row, change), ...]
        if tx in self.register:
            return "commit"                        # the client asks again: it has happened long ago
        votes = [shard.prepare(tx, row, change) for shard, row, change in work]
        word = "commit" if votes == ["yes"] * len(work) else "abort"
        if word == "commit":
            self.register.append(tx)               # from here on it has happened
        for shard, _, _ in work:
            shard.finish(tx, word)
        return word

if __name__ == "__main__":
    s3, s7, c = Shard("shard 3", {"Ana": 500}), Shard("shard 7", {"Bruno": 50}), Coordinator()
    for tx, amount in (("T1", 100), ("T2", 900)):
        word = c.transfer(tx, [(s3, "Ana", -amount), (s7, "Bruno", +amount)])
        print(f"{tx}, {amount} from Ana to Bruno: {word:6}  {s3.rows} {s7.rows}")
    print("T1 once more:", c.transfer("T1", [(s3, "Ana", -100), (s7, "Bruno", +100)]), s3.rows, s7.rows)
    assert (s3.rows["Ana"], s7.rows["Bruno"]) == (400, 150)
    print("log of shard 3:", s3.log)
    print("log of shard 7:", s7.log)
    print("register of C: ", c.register)
