# Exercise 4: C is dead, and the shards may ask each other. When does that help? Run: python3 ex4.py
from step3 import SafeShard, SafeCoordinator, Crash, Dead

def state(shard):
    if shard.ready:
        return "has promised"
    return "has the word " + shard.log[-1][0] if shard.log else "hasn't voted"

def ask_the_other(other):                          # None: it doesn't know either
    if other.ready:
        return None
    if not other.log:
        other.log.append(("abort", "T1"))          # it writes its no first ...
        other.over.add("T1")                       # ... and refuses the question from now on
        return "abort"
    return other.log[-1][0]

print(f"{'C dies':40} {'shard 3':20} {'shard 7':20} asking each other")
for at in range(2, 6):
    crash = SafeShard.crash = SafeCoordinator.crash = Crash("C", at)
    s3, s7 = SafeShard("shard 3", {"Ana": 500}), SafeShard("shard 7", {"Bruno": 50})
    try:
        SafeCoordinator().transfer("T1", [(s3, "Ana", -100), (s7, "Bruno", +100)])
    except Dead:
        pass
    was, new = f"{state(s3):20} {state(s7):20}", not s7.log
    words = [ask_the_other(other) for one, other in ((s3, s7), (s7, s3)) if one.ready]
    print(f"{crash.where:40} {was} {'ends it: ' + words[0] if words[0] else 'nobody knows'}")
    if new:
        late = s7.prepare("T1", "Bruno", +100)     # C's question arrives after all
        s7.wake()                                  # and once more after a crash of shard 7
        late = late, s7.prepare("T1", "Bruno", +100)
        assert late == ("no", "no")
        print(f"{'':40} C's late question to shard 7: {late[0]}, and after a restart: {late[1]}")
