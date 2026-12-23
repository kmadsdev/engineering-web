# Redis's 24 bits per key, as evict.c of 8.12.2 fills them. Run: python3 counter.py
import random
from datetime import datetime, timezone

def expected(count, factor=10):                # reads needed until the counter shows `count`: one step costs b x factor + 1
    n = count - 5
    return n + factor * n * (n - 1) // 2
assert expected(142) == 137 + 10 * 137 * 136 // 2 == 93297

def after(reads, dice, factor=10):
    c = 5
    for _ in range(reads):
        if c < 255 and dice.random() < 1 / (max(c - 5, 0) * factor + 1):
            c += 1
    return c

dice = random.Random(3)
print("reads      counter (mean of 9 runs)   redis.conf")
for reads, doc in ((100, 10), (1000, 18), (100_000, 142), (1_000_000, 255)):
    print(f"{reads:9,} {sum(after(reads, dice) for _ in range(9)) / 9:12.0f} {doc:25}")
print(f"full (255) after about {expected(255):,} reads without decay")

print("\nreads/s      counter that decay of 1 a minute holds")
for name, per_s in (("hottest fragment", 620), ("popular price", 10), ("average fragment", 0.0025)):
    a_minute = per_s * 60                      # it rises until one minute of reads buys one step: b x 10 + 1 = reads
    c = min(255, 5 + (a_minute - 1) / 10) if a_minute > 1 else 0
    print(f"{per_s:<8} {name:18} " + (f"{c:.0f}" if a_minute > 1 else f"0 or 1: read once in {1 / a_minute:.1f} minutes, minus 1 each minute"))
print(f"all keys above {(250 * 10 + 1) / 60:.0f} reads/s show 255")

now = int(datetime(2026, 12, 23, 12, 0, tzinfo=timezone.utc).timestamp())
lru, lfu = now & 0xffffff, (now // 60 & 0xffff) << 8 | 65
print(f"\nnoon of 23 December 2026 = {now} s = minute {now // 60}")
print(f"LRU field  {lru:024b} = 0x{lru:06x}, starts again after {2**24 / 86400:.0f} days")
print(f"LFU field  {lfu:024b} = 0x{lfu:06x} = minute 0x{lfu >> 8:04x}, counter {lfu & 255}, starts again after {2**16 / 1440:.1f} days")

error = b"-OOM command not allowed when used memory > 'maxmemory'.\r\n"
print(f"\nthe answer of a full cache that may not evict, {len(error)} bytes: {error}")
