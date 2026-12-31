# Step 2: stop S3 after every single instruction, and count the leaders of term 8.
from step1 import Disk, Voter

def leaders(voter, stop, crash="power_cut"):
    disk, votes = Disk(), {"S2": 2, "S5": 2}   # S2 has S2 and S4, S5 has S5 and S1. S3 decides
    def say_to(who):
        def say(word):
            votes[who] += word == "yes"
        return say
    vote = voter(disk).ask(8, "S2", say_to("S2"))
    done = "nothing"
    for _ in range(stop):
        done = next(vote)
    getattr(disk, crash)()                     # S3 dies here
    for _ in voter(disk).ask(8, "S5", say_to("S5")):
        pass                                   # it's back, and S5 asks
    return done, [who for who, n in votes.items() if n >= 3]

def table(voter):
    wrong = 0
    for stop in range(5):
        done, won = leaders(voter, stop)
        wrong += len(won) > 1
        print(f"stopped after {done:9} leaders of term 8: {' and '.join(won) or 'none'}")
    return wrong

if __name__ == "__main__":
    wrong = table(Voter)
    print(f"{wrong} of 5 stops give two leaders")
    assert wrong == 2
