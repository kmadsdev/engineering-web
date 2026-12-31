# Step 3: the same instructions in the right order. First on the disk, then out of the house.
from step1 import Disk, Voter
from step2 import table

class Careful(Voter):
    def ask(self, term, who, say):
        if self.head.get(term, who) != who:
            say("no")
            return
        self.head[term] = who;            yield "remember"
        self.disk.write((term, who));     yield "write"
        self.disk.flush();                yield "flush"
        say("yes");                       yield "say yes"

if __name__ == "__main__":
    wrong = table(Careful)
    print(f"{wrong} of 5 stops give two leaders")
    assert wrong == 0

    disk, heard = Disk(), []                   # stopped between flush and yes: S2 never got its answer
    vote = Careful(disk).ask(8, "S2", heard.append)
    for _ in range(3):
        next(vote)
    disk.power_cut()
    for _ in Careful(disk).ask(8, "S2", heard.append):
        pass
    print("S2 asks a second time and hears:", heard[0])
    assert heard == ["yes"]
