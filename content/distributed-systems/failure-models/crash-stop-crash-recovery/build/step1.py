# Step 1: a voter that says yes first and writes afterwards. The power goes in between.
class Disk:
    def __init__(self):
        self.cache, self.flash = [], []        # what write() accepted, and what a flush made safe
    def write(self, line):
        self.cache.append(line)
    def flush(self):
        self.flash += self.cache
        self.cache = []
    def power_cut(self):
        self.cache = []

class Voter:
    def __init__(self, disk):                  # a start: the head is empty, so read the book
        self.disk, self.head = disk, dict(disk.flash)
    def ask(self, term, who, say):             # one instruction, then a yield: here it can be stopped
        if self.head.get(term, who) != who:
            say("no")
            return
        self.head[term] = who;            yield "remember"
        say("yes");                       yield "say yes"
        self.disk.write((term, who));     yield "write"
        self.disk.flush();                yield "flush"

if __name__ == "__main__":
    disk = Disk()
    ilse = Voter(disk).ask(8, "S2", lambda word: print("S3 to S2:", word))
    print("done:", next(ilse))
    print("done:", next(ilse))
    disk.power_cut()
    print("power cut. On the disk:", disk.flash)
    for _ in Voter(disk).ask(8, "S5", lambda word: print("S3 to S5:", word)):
        pass
