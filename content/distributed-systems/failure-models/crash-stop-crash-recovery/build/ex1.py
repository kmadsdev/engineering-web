# Exercise 1: S3 does everything right. But S2 asks for votes before its vote for itself is on the disk.
from step1 import Disk, Voter
from step3 import Careful

def term_8(own_vote):
    disks = {name: Disk() for name in ("S1", "S2", "S3", "S4", "S5")}
    votes = {"S2": 0, "S5": 0}
    def ask(voter, name, who, stop=9):
        def say(word):
            votes[who] += word == "yes"
        for n, _ in enumerate(voter(disks[name]).ask(8, who, say), 1):
            if n == stop:
                return
    ask(own_vote, "S2", "S2", stop=2 if own_vote is Voter else 4)   # it counts itself and goes on
    ask(Careful, "S3", "S2")
    ask(Careful, "S4", "S2")
    disks["S2"].power_cut()                    # S2, the new leader, loses power and comes back
    for name in ("S5", "S1", "S2"):
        ask(Careful, name, "S5")
    return votes

for name, own_vote in (("S2 speaks first", Voter), ("S2 writes first", Careful)):
    votes = term_8(own_vote)
    print(f"{name}: S2 got {votes['S2']} votes, S5 got {votes['S5']}")
assert term_8(Voter) == {"S2": 3, "S5": 3} and term_8(Careful) == {"S2": 3, "S5": 2}
