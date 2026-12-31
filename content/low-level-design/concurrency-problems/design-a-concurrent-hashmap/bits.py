"""The numbers of the page that need no clock. Run it with: python3 bits.py
One part alone: python3 bits.py bit (or sizectl, check, ranges, locks, copied, memory)"""
import math, random, sys

BINS = 2 ** 21

def stamp(n): return (32 - n.bit_length()) | 1 << 15                 # resizeStamp in Java's source
def signed(x): return x - (1 << 32) if x >> 31 else x

def part_bit():
    print("One more bit of the number decides, 8 hooks become 16")
    for k in (3, 11, 19):
        print("  %2d = %s  hook %d, bit 8 is %d, new hook %2d" % (k, format(k, "05b"), k % 8, k >> 3 & 1, k % 16))
        assert k % 16 == k % 8 + (k & 8)

def part_sizectl():
    print("sizeCtl while a table of 8 bins grows")
    rs = stamp(8) << 16
    assert rs == 0x801C0000
    for helpers, words in ((2, "one thread moves"), (1, "the last one checks and switches")):
        print("  %08x = %d  %s" % (rs + helpers, signed(rs + helpers), words))
    print("  %08x  two threads move a table of 64 bins" % ((stamp(64) << 16) + 3))
    assert stamp(64) == 0x8019

def part_check():
    print("A move of 8 bins at its end: sizeCtl %08x. Old line compares it with %08x, new line with %08x" %
          ((stamp(8) << 16) + 1, stamp(8) + 1, (stamp(8) << 16) + 1))
    print("The check of 2014 against the one of 2018, for all 27 sizes from 8 to 2^29 bins")
    old = new = 0
    for n in (1 << e for e in range(3, 30)):
        for helpers in range(1, 65536):
            sc = signed((stamp(n) << 16) + helpers)
            old += sc == stamp(n) + 65535                               # stamp not shifted: always positive
            new += sc == signed(stamp(n) << 16) + 65535
    print("  the limit of 65,535 is recognized %d times with the old line, %d times with the new one" % (old, new))
    assert (old, new) == (0, 27)

def part_ranges():
    n, cpus = BINS, 10
    stride = max((n >> 3) // cpus, 16)
    print("Ranges: %s bins, %d processors: %s bins per range, %d ranges" % (f"{n:,}", cpus, f"{stride:,}", math.ceil(n / stride)))

def part_locks():
    print("Chance that ten calls at the same moment need ten different locks")
    for locks in (1, 16, 64, 2 ** 21):
        free = math.prod(1 - i / locks for i in range(10))
        print("  %9s locks: %.3f %% all different, on average %.2f locks in use" %
              (f"{locks:,}", 100 * free, locks * (1 - (1 - 1 / locks) ** 10)))

def part_copied():
    def share_copied(entries, bins, dice):                              # nodes in front of the last run
        lists = {}
        for _ in range(entries):
            h = dice.getrandbits(32)
            lists.setdefault(h % bins, []).append(h & bins and 1)
        copied = 0
        for bits in lists.values():
            run = len(bits) - 1
            while run and bits[run - 1] == bits[-1]: run -= 1
            copied += run
        return copied / entries
    print("Nodes that must be copied when a table with 0.75 entries per bin doubles: %.1f %%" %
          (100 * share_copied(786432, 2 ** 20, random.Random(149))))

def part_memory():
    print("Memory: %s entries x (32 node + 24 key + 24 value) + %s bins x 4 = %.0f million bytes" %
          (f"{10**6:,}", f"{BINS:,}", (10**6 * 80 + BINS * 4) / 1e6))

PARTS = {"bit": part_bit, "sizectl": part_sizectl, "check": part_check, "ranges": part_ranges,
         "locks": part_locks, "copied": part_copied, "memory": part_memory}

if __name__ == "__main__":
    wanted = sys.argv[1:] or list(PARTS)
    if any(w not in PARTS for w in wanted):
        sys.exit("Say one of: " + ", ".join(PARTS))
    for w in wanted:
        PARTS[w]()
