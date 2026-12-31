# Step 3: the map has a number, and a shard refuses what isn't its own. Run: python3 step3.py
from step1 import slot

class Moved(Exception): pass

class MapStore:                                             # the plan at the entrance, there's only one
    def __init__(self): self.epoch, self.shard_of = 7, {s: s % 16 for s in range(1024)}
    def switch(self, s, shard):
        self.epoch += 1; self.shard_of[s] = shard
        return self.epoch

class Shard:
    def __init__(self, n, store, check=True):
        self.n, self.check, self.slots, self.epoch = n, check, {}, {}   # epoch: slot -> number under which it's ours
        for s, shard in store.shard_of.items():
            if shard == n: self.slots[s], self.epoch[s] = {}, store.epoch
    def write(self, key, change, epoch):
        s = slot(key)
        if self.check and s not in self.epoch: raise Moved(f"slot {s} isn't on shard {self.n}")
        if self.check and epoch < self.epoch[s]: raise Moved(f"map {epoch} is older than {self.epoch[s]}")
        rows = self.slots.setdefault(s, {}); rows[key] = rows.get(key, 0) + change
        return rows[key]

class Client:
    def __init__(self, name, store, shards):
        self.name, self.store, self.shards, self.asked = name, store, shards, 0
        self.learn()
    def learn(self): self.epoch, self.map = self.store.epoch, dict(self.store.shard_of)
    def write(self, key, change):
        while True:
            self.asked += 1; n = self.map[slot(key)]
            try: return n, self.shards[n].write(key, change, self.epoch)
            except Moved as e:
                print(f"  {self.name} asks shard {n} with map {self.epoch}: MOVED, {e}")
                self.learn()                                # the note on the door

def switch(s, old, new, store):
    rows = old.slots.pop(s); old.epoch.pop(s, None)         # the old shard refuses first ...
    epoch = store.switch(s, new.n)                          # ... then the map changes ...
    new.slots[s], new.epoch[s] = rows, epoch                # ... then the new shard opens
    return epoch

def town(check=True):
    store = MapStore(); shards = {n: Shard(n, store, check) for n in range(32)}
    return store, shards

if __name__ == "__main__":
    store, shards = town()
    ana, sorensen = Client("Ana", store, shards), Client("Sorensen", store, shards)
    print("map 7:", ana.write("account:7", 50000))
    print("the slot moves, the map is now", switch(563, shards[3], shards[19], store))
    ana.learn()
    print("Ana's new map:", ana.write("account:7", -10000))
    print("an old map in the pocket:"); print("  then", sorensen.write("account:7", -500))
    assert shards[19].slots[563]["account:7"] == 39500 and sorensen.asked == 2
