# Step 1: a slot is copied to another shard, and meanwhile somebody pays. Run: python3 step1.py
from binascii import crc_hqx

def slot(key):                                  # the class of a key: never changes
    return crc_hqx(key.encode(), 0) % 1024      # CRC16, the same rule as in Redis Cluster

shards = {n: {} for n in range(32)}             # shard -> slot -> key -> balance in cents
shard_of = {s: s % 16 for s in range(1024)}     # the shard map, the plan at the entrance

def write(key, change):
    rows = shards[shard_of[slot(key)]].setdefault(slot(key), {})
    rows[key] = rows.get(key, 0) + change

def read(key):
    return shards[shard_of[slot(key)]][slot(key)][key]

if __name__ == "__main__":
    write("account:7", 50000)                   # Ana has 500.00
    s = slot("account:7")
    print(f"account:7 is in slot {s}, on shard {shard_of[s]}")
    copy = dict(shards[3][s])                   # the folder is copied ...
    write("account:7", -10000)                  # ... and Ana pays 100.00 while the copy is on its way
    print(f"Ana pays 100.00 and sees {read('account:7') / 100:.2f}")
    shards[19][s] = copy                        # the copy arrives
    shard_of[s] = 19                            # the plan is changed
    del shards[3][s]                            # the old folder is thrown away
    print(f"after the move, on shard {shard_of[s]}: {read('account:7') / 100:.2f}")
