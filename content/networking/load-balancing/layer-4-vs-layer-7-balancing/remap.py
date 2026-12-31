# How many open connections land on a stranger when something changes behind one address?
# 4 layer 4 nodes, 12 proxies, 200,000 connections, five ways to choose. Run: python3 remap.py
import hashlib

NODES, PROXIES, FLOWS = [1, 2, 3, 4], list(range(1, 13)), 200_000

def mix(x):                                             # a fast, well-spread hash of one number
    x = (x + 0x9E3779B97F4A7C15) & (2**64 - 1)
    x = ((x ^ x >> 30) * 0xBF58476D1CE4E5B9) & (2**64 - 1)
    x = ((x ^ x >> 27) * 0x94D049BB133111EB) & (2**64 - 1)
    return x ^ x >> 31

def five_tuple(src, sport, dst="198.51.100.80", dport=443, proto=6):
    return int.from_bytes(hashlib.sha256(f"{src} {sport} {dst} {dport} {proto}".encode()).digest()[:8], "big")

def maglev(names, size=65_537):                         # Google's table: the servers take turns in picking free rows
    place = {n: (mix(n) % size, mix(n + 1000) % (size - 1) + 1) for n in names}
    table, turn, left = [None] * size, dict.fromkeys(names, 0), size
    while left:
        for n in names:
            offset, skip = place[n]
            while table[(row := (offset + turn[n] * skip) % size)] is not None:
                turn[n] += 1
            table[row] = n
            left -= 1
            if not left:
                break
    return table

def ranked(size=65_536):                                # GitHub's table: every row has an order of all proxies
    return [sorted(PROXIES, key=lambda n: mix(row * 64 + n)) for row in range(size)]

def main():
    flows = [mix(i) for i in range(FLOWS)]
    node = lambda f, nodes: nodes[(f >> 20) % len(nodes)]           # the router's own choice
    kept = lambda f: node(f, NODES) != 4                            # a router that moves only what it must
    without = lambda *gone: [p for p in PROXIES if p not in gone]
    share = lambda hits: 100 * sum(hits) / FLOWS
    moved = [node(f, NODES) != node(f, NODES[:3]) for f in flows]   # node 4 is lost: which flows change nodes?

    by_mod = lambda f, ps: ps[f % len(ps)]
    full, less, less2 = maglev(PROXIES), maglev(without(7)), maglev(without(7, 8))
    by_table = lambda f, t: t[f % len(t)]
    mod_b = [by_mod(f, PROXIES) != by_mod(f, without(7)) for f in flows]
    tab_b = [by_table(f, full) != by_table(f, less) for f in flows]

    # Two in a row: the first half of the flows is older than the change of 7, the second half younger. Then 8 goes too.
    half = FLOWS // 2
    mod_d = [by_mod(f, PROXIES if i < half else without(7)) != by_mod(f, without(7, 8)) for i, f in enumerate(flows)]
    tab_d = [by_table(f, full if i < half else less) != by_table(f, less2) for i, f in enumerate(flows)]
    rank = ranked()
    def pair(row, gone):                                # first choice, and the one place where it may also ask
        first = next(p for p in rank[row] if p not in gone)
        before = next(p for p in rank[row] if p not in gone[:-1])
        return first, before if before != first else next(p for p in rank[row] if p != first)
    def chance(f, born, now):
        row = f % 65_536
        return next(p for p in rank[row] if p not in born) not in pair(row, now)
    two_b = [chance(f, (), (7,)) for f in flows]
    two_d = [chance(f, () if i < half else (7,), (7, 8)) for i, f in enumerate(flows)]

    both = lambda a, b: [x and y for x, y in zip(a, b)]
    rows = [("in turn, own table", moved, [not kept(f) for f in flows], [False] * FLOWS, moved, [False] * FLOWS),
            ("remainder, no table", [False], [False], mod_b, mod_b, mod_d),
            ("Maglev rule, no table", [False], [False], tab_b, tab_b, tab_d),
            ("Maglev rule, own table", [False], [False], [False], both(moved, tab_b), [False]),
            ("second chance, no table", [False], [False], two_b, two_b, two_d)]
    print("connections that land on a stranger        a node   a node*  a proxy  proxy leaves,  two proxies")
    print("                                           is lost  is lost  leaves   a node is lost  in a row")
    for name, *cells in rows:
        print(f"{name:<41}" + "".join(f"{share(c):>{w}.1f}%" for c, w in zip(cells, (8, 8, 8, 14, 12))))
    print("* with a router that moves only the flows of the lost node")
    print(f"by hand: 1 - 1/4 = {1 - 1/4:.1%}, 1 - 1/12 = {1 - 1/12:.1%}, 1/12 = {1/12:.1%}, "
          f"{share(moved):.1f}% x {share(tab_b):.1f}% = {share(moved) * share(tab_b) / 100:.1f}%")
    more = maglev(PROXIES + [13])
    print(f"a 13th proxy is added, no table: Maglev rule {share([by_table(f, full) != by_table(f, more) for f in flows]):.1f}%, "
          f"remainder {share([by_mod(f, PROXIES) != by_mod(f, PROXIES + [13]) for f in flows]):.1f}%")
    assert abs(share(moved) - 75) < 1 and abs(share(mod_b) - 91.7) < 1 and not any(two_b)
    f = five_tuple("192.0.2.10", 51000)
    print(f"the page's connection: node {node(f, NODES)}, proxy {by_table(f, full)}")

if __name__ == "__main__":
    main()
