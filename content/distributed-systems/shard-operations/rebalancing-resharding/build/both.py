# Break it: the new shard opens before the old one lets go. Run: python3 both.py
from step3 import Client, town

def switch(s, old, new, store, sorensen):
    epoch = store.switch(s, new.n)
    new.slots[s], new.epoch[s] = dict(old.slots[s]), epoch      # the new shard opens ...
    n, balance = sorensen.write("account:7", -10000)            # ... a payment comes with map 7 ...
    print(f"Sorensen pays 100.00 on shard {n}: confirmed, {balance / 100:.2f} left")
    old.slots.pop(s); old.epoch.pop(s)                          # ... and only now the old one lets go

store, shards = town(); sorensen = Client("Sorensen", store, shards)
sorensen.write("account:7", 50000)
switch(563, shards[3], shards[19], store, sorensen)
print(f"shard 19 has {shards[19].slots[563]['account:7'] / 100:.2f}")
