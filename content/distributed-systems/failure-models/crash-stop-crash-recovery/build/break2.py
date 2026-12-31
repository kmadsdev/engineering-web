# Break it 2: the flush fails once, and the voter tries again. The disk behaves like Linux with ext4 or XFS.
from step1 import Disk
from step3 import Careful

class SickDisk(Disk):
    failures = 1
    def flush(self):
        if self.failures:
            self.failures -= 1
            self.cache = []                    # the pages count as clean now, although nothing was written
            raise OSError(5, "Input/output error")
        super().flush()

class Retry(Careful):
    def ask(self, term, who, say):
        for step in super().ask(term, who, say):
            yield step
            if step == "write":
                try:
                    self.disk.flush()
                except OSError as error:
                    print("  flush:", error.strerror, "- so once more")

def run(voter):
    disk, leaders = SickDisk(), []
    def asks(who):
        try:
            for _ in voter(disk).ask(8, who, lambda word: word == "yes" and leaders.append(who)):
                pass
        except OSError as error:
            print("  flush:", error.strerror, "- S3 stops without an answer")
    asks("S2")
    disk.power_cut()
    asks("S5")
    print("  S3 said yes to", " and ".join(leaders))
    return leaders

print("try again:")
assert run(Retry) == ["S2", "S5"]
print("stop:")
assert run(Careful) == ["S5"]
