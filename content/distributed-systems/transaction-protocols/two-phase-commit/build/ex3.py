# Exercise 3: somebody adds up both accounts while T1 is under way. Run: python3 ex3.py
from step2 import Shard

def start():
    return Shard("shard 3", {"Ana": 500}), Shard("shard 7", {"Bruno": 50})

def show(who, a, b):
    print(f"{who:52} {a} + {b} = {a + b}")

s3, s7 = start()                                   # 1. looks at both between the two words
s3.prepare("T1", "Ana", -100), s7.prepare("T1", "Bruno", +100)
s3.finish("T1", "commit")
show("between the two words, ignores promises:", s3.rows["Ana"], s7.rows["Bruno"])
print(f"{'between the two words, waits at promised rows:':52} waits, shard 7 is still locked: {bool(s7.locks)}")

s3, s7 = start()                                   # 2. reads Ana, then T1 runs from start to end, then Bruno
a = s3.rows["Ana"]
s3.prepare("T1", "Ana", -100), s7.prepare("T1", "Bruno", +100)
s3.finish("T1", "commit"), s7.finish("T1", "commit")
assert not s7.locks                                # it has never met a promised row
show("one after the other, waits at promised rows:", a, s7.rows["Bruno"])

s3, s7 = start()                                   # 3. locks what it reads, until it has read everything
s3.locks["Ana"] = "reader"
a = s3.rows["Ana"]
vote = s3.prepare("T1", "Ana", -100)               # T1 has to come again later
s7.locks["Bruno"] = "reader"
show(f"one after the other, keeps its own locks (T1: {vote}):", a, s7.rows["Bruno"])
