# Step 5: the book is gone. An empty disk must not be taken for a book without promises.
from step1 import Disk
from step3 import Careful

MEMBERS = {"S1", "S2", "S3", "S4", "S5"}       # kept by the group, not by S3

class Lost(Exception):
    pass

def first_start(name, disk):                   # only once, when the group is founded
    disk.write((0, name))                      # line 0 says whose book this is
    disk.flush()
    return Careful(disk)

def start(name, disk):                         # every later start
    if name in MEMBERS and (0, name) not in disk.flash:
        raise Lost(f"{name} is a member, but this disk isn't its book. Remove {name}, add a new member.")
    return Careful(disk)

def ask(voter, term, who):
    heard = []
    for _ in voter.ask(term, who, heard.append):
        pass
    return heard[0]

if __name__ == "__main__":
    disk = Disk()
    print("S3 to S2:", ask(first_start("S3", disk), 8, "S2"))
    disk.power_cut()
    print("restart with its disk. S3 to S5:", ask(start("S3", disk), 8, "S5"))
    print("restart with a new disk, no question asked. S3 to S5:", ask(Careful(Disk()), 8, "S5"))
    try:
        start("S3", Disk())
        raise SystemExit("this must not happen")
    except Lost as reason:
        print("restart with a new disk, with the check:", reason)

    disk = Disk()                              # and a disk that isn't empty, but old
    voter = first_start("S3", disk)
    backup = Disk()
    backup.flash = list(disk.flash)            # copied before the vote
    ask(voter, 8, "S2")
    print("restart with a backup from yesterday, with the check. S3 to S5:", ask(start("S3", backup), 8, "S5"))
