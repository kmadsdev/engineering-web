# Break it: three accidents, each without its protection and then with it. Run: python3 break.py
import contextlib, io
from step3 import Client, Moved, switch, town

def nobody_checks(check):
    """The shard takes whatever comes. Its old rows still lie there, for the way back."""
    store, shards = town(check); sorensen = Client("Sorensen", store, shards)
    sorensen.write("account:7", 50000)
    copy = dict(shards[3].slots[563]); switch(563, shards[3], shards[19], store); shards[3].slots[563] = copy
    with contextlib.redirect_stdout(io.StringIO()): where, value = sorensen.write("account:7", -500)
    return f"the write went to shard {where}, shard 19 has {shards[19].slots[563]['account:7'] / 100:.2f}"

def old_map_comes_late(numbers):
    """Maps are sent around. Map 7 was slow and arrives after map 8, again and again."""
    store, shards = town(); old = (store.epoch, dict(store.shard_of))
    c = Client("Sorensen", store, shards); c.learn = lambda: None
    switch(563, shards[3], shards[19], store); new = (store.epoch, dict(store.shard_of))
    refused = 0
    for epoch, shard_of in (new, old, new, old, new, old):
        if not numbers or epoch > c.epoch: c.epoch, c.map = epoch, shard_of
        try: shards[c.map[563]].write("account:7", 100, c.epoch)
        except Moved: refused += 1
    return f"{refused} of 6 writes refused"

def slot_comes_back(numbers):
    """563 goes to 19 and back to 3. Then the order 'delete 563 on shard 3' of the first move arrives."""
    store, shards = town(); ana = Client("Ana", store, shards); ana.write("account:7", 50000)
    order = switch(563, shards[3], shards[19], store)           # the order carries the number of its move
    switch(563, shards[19], shards[3], store)
    if not numbers or order > shards[3].epoch[563]: shards[3].slots[563] = {}
    return f"rows of slot 563 on shard 3: {len(shards[3].slots[563])}"

if __name__ == "__main__":
    for name, cure, play in (("a client has an old map", "the shard checks", nobody_checks), ("an old map comes late", "maps have numbers", old_map_comes_late),
                             ("an old order comes late", "orders have numbers", slot_comes_back)):
        for on in (False, True): print(f"{name:24} {cure:19} {'yes' if on else 'no ':4} {play(on)}")
