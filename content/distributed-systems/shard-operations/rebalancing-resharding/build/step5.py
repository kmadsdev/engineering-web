# Step 5: a plan for the 17th server that moves as little as possible. Run: python3 step5.py
from collections import Counter

def plan(load, owner, servers, band=0.0, limit=1024):
    """Greedy: from the fullest server to the emptiest, the slot that narrows the gap most. Stops inside the band."""
    owner = dict(owner); total = {n: 0.0 for n in servers}; moves = []
    for s, n in owner.items(): total[n] += load[s]
    mean = sum(total.values()) / len(servers)
    while len(moves) < limit:
        empty = min(total, key=total.get)
        for full in sorted(total, key=total.get, reverse=True):         # a server with one huge slot can't be helped: try the next
            gap = total[full] - total[empty]
            if gap <= 2 * band * mean: return moves, owner, max(total.values()) / mean      # near enough
            best = min((s for s in owner if owner[s] == full), key=lambda s: abs(gap / 2 - load[s]), default=None)
            if best is not None and load[best] < gap - 1e-9: break      # the two come closer, and don't just swap
        else: break
        owner[best] = empty; total[full] -= load[best]; total[empty] += load[best]; moves.append((best, full, empty))
    return moves, owner, max(total.values()) / mean

if __name__ == "__main__":
    sixteen = {s: s % 16 for s in range(1024)}
    same = {s: 1.0 for s in range(1024)}
    print("stamp % 17:      ", sum(s % 16 != s % 17 for s in range(1024)), "of 1024 slots move")
    moves, owner, full = plan(same, sixteen, range(17))
    print(f"plan, equal slots: {len(moves)} move, fullest {full:.3f} x the mean")
    assert len(moves) == 1024 // 17 and set(Counter(owner.values()).values()) == {60, 61}
    real = {s: 4000 / 1022 for s in range(1024)}                # 5,000 writes a second in all
    real[563] = 800.0; real[51] = 200.0                         # a very busy slot and a busy one, both on shard 3
    for band in (0.0, 0.1):
        moves, owner, full = plan(real, sixteen, range(17), band)
        print(f"plan by writes, band {band:.0%}: {len(moves)} move, fullest {full:.2f} x the mean, "
              f"slot 563 stays on {owner[563]} with {sum(n == owner[563] for n in owner.values())} slots")
