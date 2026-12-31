# The sums of the page. Run: python3 model.py times | catchup | cures | limits | wait | shape
import sys
TB, GB, MB = 1e12, 1e9, 1e6
DATA, SHARDS, SLOTS = 2 * TB, 16, 1024
COPY, DISK, APPLY = 50 * MB, 200 * MB, 2000             # bytes/s of one copy, bytes/s of a server's disk, changes/s
WRITES, BUSY = 5000, 800                                # a second: all together, the busiest slot
SLOT, SHARD = DATA / SLOTS, DATA / SHARDS

def clock(s): return f"{s:.0f} s" if s < 120 else f"{s / 60:.1f} min" if s < 7200 else f"{s / 3600:.1f} h"

REPAIR = 25 * MB                                        # after a loss, each server reads and writes at this speed

def times():
    one = SLOT / COPY
    print(f"one slot: {SLOT / GB:.2f} GB, {one:.1f} s. One shard: {SHARD / GB:.0f} GB")
    for name, slots, side_by_side in (("16 to 17, one new server takes all", 60, 1), ("the same, from 4 old servers at once", 60, 4), ("16 to 32, one pair after the other", 512, 1),
                                      ("16 to 32, 16 pairs side by side", 512, 16)):
        print(f"{name:37} {slots:4} slots = {slots * SLOT / GB:5.0f} GB   {clock(slots * one / side_by_side)}")
    assert abs(512 * one / 16 - SHARD / 2 / COPY) < 1e-6

def catchup():
    print("writes/s   one slot (39 s)          half a shard (20.8 min)")
    for w in (5, 156, 800, 1500, 1900):
        cells = []
        for copied in (SLOT, SHARD / 2):
            t = copied / COPY; late = t * w; cells.append(f"{late:9,.0f} late, {clock(late / (APPLY - w)):>8}")
        print(f"{w:8}   {cells[0]}   {cells[1]}")
    print(f"{APPLY:8}   never                    never")
    assert round(SLOT / COPY * 800 / (APPLY - 800)) == 26

def cures():
    one = SLOT / COPY
    def done(copied, w, apply, after=None):                     # after: writes a second once the copy is there
        after = w if after is None else after
        return clock(copied * w / (apply - after)) if apply > after else "never"
    print("catching up, with ...             1,900 writes/s   2,500 writes/s")
    for name, how in (("no cure", lambda w: done(one, w, APPLY)), ("writers slowed to 1,000/s", lambda w: done(one, w, APPLY, 1000)), ("two appliers side by side", lambda w: done(one, w, 2 * APPLY)),
                      ("half the slot, half the writes", lambda w: done(one / 2, w / 2, APPLY)),
                      ("four appliers side by side", lambda w: done(one, w, 4 * APPLY))):
        print(f"{name:30} {how(1900):>16} {how(2500):>16}")

def limits():
    print("customers   no move      one at 10 MB/s   one at 50 MB/s   three at 50 MB/s")
    for u in (0.30, 0.55, 0.80):
        cells = []
        for k, speed in ((0, 0), (1, 10 * MB), (1, 50 * MB), (3, 50 * MB)):
            x = u + k * speed / DISK
            cells.append(f"{x:4.0%}, " + (f"wait x{1 / (1 - x):.1f}" if x < 1 else "too much"))
        print(f"{u:9.0%}   " + "   ".join(f"{c:14}" for c in cells))
    print(f"one slot at 10 MB/s: {SLOT / (10 * MB):.0f} s")

def wait():
    peers, back = 15, SHARD / (15 * REPAIR)
    print(f"a dead shard's 64 slots, copied by {peers} others at once: {back:.0f} s")
    print("wait before copying   a restart of 5 min   gone for good: copies are back after")
    for minutes in (0, 1, 5, 15, 30):
        vain = min(SHARD, max(0, 300 - 60 * minutes) * peers * REPAIR)
        print(f"{minutes:12} min      {vain / GB:5.0f} GB in vain      {minutes + back / 60:5.1f} min")

def shape():
    stay = [s for s in range(SLOTS) if s % 16 == s % 32]
    print(f"slots that stay: {len(stay)}, that move: {SLOTS - len(stay)}, each by exactly 16 shards: "
          f"{all(s % 32 - s % 16 == 16 for s in range(SLOTS) if s not in set(stay))}")
    print("shard 3 keeps", [s for s in range(SLOTS) if s % 32 == 3][:4], "... and gives", [s for s in range(SLOTS) if s % 32 == 19][:4], "...")
    print("slot 563: 563 % 16 =", 563 % 16, "and 563 % 32 =", 563 % 32)

if __name__ == "__main__":
    {"times": times, "catchup": catchup, "cures": cures, "limits": limits, "wait": wait, "shape": shape}[sys.argv[1] if len(sys.argv) > 1 else "times"]()
