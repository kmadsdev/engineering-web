# Step 1: twelve streets, four children, one list. A street has exactly one owner.
STREETS = 12
NAMES = ("Frida", "Matteo", "Lorcan", "Uma")

def divide(members, old):
    """A new list, {street: child}. Everybody keeps what they have, as long as the shares stay fair."""
    least, extra = divmod(STREETS, len(members))
    has = lambda m: sum(1 for owner in old.values() if owner == m)
    room = {m: least for m in members}
    for m in sorted(members, key=has, reverse=True)[:extra]:
        room[m] += 1                                          # who has most may keep one more
    new = {}
    for street in range(STREETS):                             # first what stays where it is
        m = old.get(street)
        if room.get(m, 0) > 0: new[street] = m; room[m] -= 1
    for street in range(STREETS):                             # then what's left, to the next one with room
        if street not in new:
            m = next(m for m in members if room[m] > 0)
            new[street] = m; room[m] -= 1
    return new

def show(owner, members):
    return "  ".join(f"{m} {[s for s in owner if owner[s] == m]}" for m in members)

if __name__ == "__main__":
    first = divide(NAMES, {})
    print("list 6:", show(first, NAMES))
    rest = [m for m in NAMES if m != "Lorcan"]
    print("list 7:", show(divide(rest, first), rest))
