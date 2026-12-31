# Step 4: the mover dies at each step, and a new one goes on from its notebook. Run: python3 step4.py
from step3 import town

STEPS = ["empty the target", "copy", "catch up", "close shard 3", "last changes", "change the map", "open shard 19", "delete the rest"]
class Dead(Exception): pass
class TooOld(Exception): pass

class World:
    """What survives a dead mover: the shards, their log, the map, and the notebook."""
    def __init__(self, check=True):
        self.store, self.shards = town()
        self.check, self.newest = check, {3: 0, 19: 0, "map": 0}        # the highest mover number that each one has heard
        self.log, self.ana, self.refused = [], 0, 0
        self.notebook = {"number": 1, "slot": 563, "from": 3, "to": 19, "next": 0, "place": 0}
        self.pay(50000)
    def tell(self, who, number, work):
        """An order to a shard or to the map. Whoever gets it checks the number, in the same moment in which it's done."""
        if self.check and number < self.newest[who]: raise TooOld(f"{who} has heard mover {self.newest[who]}, not {number}")
        self.newest[who] = number
        return work()
    def pay(self, change):                                  # Ana's client always reads the newest map
        n = self.store.shard_of[563]
        try: value = self.shards[n].write("account:7", change, self.store.epoch)
        except Exception: self.refused += 1; return
        self.log.append((n, value)); self.ana += change     # only what was confirmed counts

def mover(w, die_in=None, after=False, nap=lambda: None):
    """Does the steps from the notebook on. Dies in step die_in, before or after its work, but always before the note."""
    b = w.notebook; old, new, s, me = w.shards[b["from"]], w.shards[b["to"]], b["slot"], b["number"]
    if old is new: raise ValueError("from and to are the same shard")
    while b["next"] < len(STEPS):
        i = b["next"]; name = STEPS[i]; work = {}
        if i == die_in and not after: raise Dead(name)
        if name == "empty the target":
            if s in new.epoch: raise ValueError("the target serves this slot")
            w.tell(new.n, me, lambda: new.slots.pop(s, None)); work = {"place": len(w.log)}     # the place in the log, before the copy
        elif name == "copy":
            rows = w.tell(old.n, me, lambda: dict(old.slots[s])); nap()                         # read here ...
            w.tell(new.n, me, lambda: new.slots.update({s: rows}))                              # ... written there
        elif name in ("catch up", "last changes"):
            for n, value in w.log[b["place"]:]:             # sets a value, so twice does no harm
                if n == old.n: w.tell(new.n, me, lambda: new.slots[s].update({"account:7": value}))
            work = {"place": len(w.log)}
        elif name == "close shard 3": w.tell(old.n, me, lambda: old.epoch.pop(s, None))
        elif name == "change the map":                      # the point of no return
            if w.store.shard_of[s] != new.n: w.tell("map", me, lambda: w.store.switch(s, new.n))
        elif name == "open shard 19": w.tell(new.n, me, lambda: new.epoch.update({s: w.store.epoch}))
        elif name == "delete the rest": w.tell(old.n, me, lambda: old.slots.pop(s, None))
        if i == die_in and after: raise Dead(name)
        if w.check and w.notebook["number"] != me: raise TooOld("the notebook belongs to a newer mover")
        b.update(work, next=i + 1)                          # one write into the notebook
        w.pay(-100)                                         # Ana pays 1.00 after every step

def play(die_in, after):
    w = World()
    try: mover(w, die_in, after)
    except Dead: pass
    before = w.refused
    for _ in range(3): w.pay(-100)                          # while nobody moves anything
    waits = w.refused - before
    w.notebook = dict(w.notebook, number=2)                 # the next one gets a higher number and reads the notebook
    mover(w)
    owners = [n for n in w.shards if 563 in w.shards[n].epoch]
    left = [n for n in w.shards if w.shards[n].slots.get(563)]
    assert owners == left == [19] and w.shards[19].slots[563]["account:7"] == w.ana
    return waits

if __name__ == "__main__":
    print("dies ...            before its work        after it, before the note")
    for i, name in enumerate(STEPS):
        text = ["Ana can't pay" if play(i, after) else "Ana pays on" for after in (False, True)]
        print(f"{name:18}  {text[0]:21}  {text[1]}")
    print(f"{2 * len(STEPS)} deaths, 16 new movers, no cent lost, one owner each time")
