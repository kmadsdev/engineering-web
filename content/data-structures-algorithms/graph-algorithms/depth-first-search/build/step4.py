# The passages that cut somebody off if they cave in. python3 step4.py
CAVE = ["Arch-Bell", "Arch-Cradle", "Arch-Echo", "Bell-Cradle", "Bell-Drum",
        "Cradle-Drum", "Echo-Fern", "Echo-Grotto", "Fern-Grotto"]

def bridges(passages):
    at = {}                             # chamber: its passages as (number, other end)
    for number, passage in enumerate(passages):
        a, b = passage.split("-")
        at.setdefault(a, []).append((number, b))
        at.setdefault(b, []).append((number, a))
    came, low, found = {}, {}, []
    clock = iter(range(1, 2 * len(at) + 1))     # the strokes of chalk, as in step1.py
    def visit(u, through):              # through: the passage by which we came in
        came[u] = low[u] = next(clock)
        for number, v in at[u]:
            if number == through:       # this passage, not this chamber
                continue
            if v in came:               # another way to a chamber that we know
                low[u] = min(low[u], came[v])
            else:
                visit(v, number)
                low[u] = min(low[u], low[v])
                if low[v] > came[u]:    # nothing behind v leads back to u or above
                    found.append(passages[number])
        next(clock)                     # the second stroke, on leaving
    for chamber in at:
        if chamber not in came:
            visit(chamber, None)
    return came, low, found

if __name__ == "__main__":
    came, low, found = bridges(CAVE)
    print("chamber  came  low")
    for u in came:
        print(f"{u:7} {came[u]:5} {low[u]:4}")
    print("dangerous:", *found)
    print("with a second passage between Arch and Echo:", *bridges(CAVE + ["Arch-Echo"])[2] or ["none"])
