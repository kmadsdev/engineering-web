# Step 5: a small Roaring. Each block of 65,536 members picks its own form
from step2 import holes
from step4 import MEMBERS, club, by_card
BLOCK, LIMIT = 65_536, 4_096

def pack(members):
    blocks = {}
    for m in sorted(members):
        blocks.setdefault(m // BLOCK, []).append(m % BLOCK)
    return {key: shrink(low) for key, low in blocks.items()}

def shrink(low):                               # a sorted list, or a card
    if len(low) <= LIMIT:
        return low
    row = bytearray(BLOCK // 8)
    for v in low:
        row[v // 8] |= 1 << v % 8
    return int.from_bytes(row, "little")

def both(a, b):                                # AND of two blocks
    if isinstance(a, int) and isinstance(b, int):
        x = a & b
        return shrink(list(holes(x))) if bin(x).count("1") <= LIMIT else x
    if isinstance(a, int):
        a, b = b, a                            # a is a list now
    if isinstance(b, int):
        row = b.to_bytes(BLOCK // 8, "little")
        return [v for v in a if row[v // 8] >> v % 8 & 1]
    return sorted(set(a) & set(b))

def intersect(p, q):
    return {key: both(p[key], q[key]) for key in p if key in q}

def size(p):
    return sum(BLOCK // 8 if isinstance(b, int) else 2 * len(b) for b in p.values())

def length(p):
    return sum(bin(b).count("1") if isinstance(b, int) else len(b) for b in p.values())

if __name__ == "__main__":
    lists, cards = club()
    packed = {name: pack(members) for name, members in lists.items()}
    for name, p in packed.items():
        kinds = ["card" if isinstance(b, int) else "list" for b in p.values()]
        print(f"{name:7}{kinds.count('card'):3} cards {kinds.count('list'):3} lists {size(p):8,} bytes")
    hits = intersect(packed["active"], packed["brazil"])
    stop = intersect(hits, packed["paused"])
    print("found", length(hits) - length(stop), "by blocks,", by_card(cards), "by card")
    assert length(hits) - length(stop) == by_card(cards)
