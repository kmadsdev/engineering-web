"""Every position of a ring with 1 to 5 places: which ways of counting can tell full from empty?
Run: python3 positions.py"""

def positions(size, usable):
    """All states that a ring can be in: where the head stands, and how many items lie behind it."""
    return [(head, items) for head in range(size) for items in range(usable + 1)]

def told_apart(states, view):
    """Can the number of items be worked out from what the ring stores?"""
    stored = {}
    for head, items in states: stored.setdefault(view(head, items), set()).add(items)
    return sum(len(answers) > 1 for answers in stored.values())

print("places   head and tail alone           head and count     one place left free")
for size in range(1, 6):
    states = positions(size, size)
    alone = told_apart(states, lambda head, items: (head, (head + items) % size))
    count = told_apart(states, lambda head, items: (head, items))
    gap = told_apart(positions(size + 1, size), lambda head, items: (head, (head + items) % (size + 1)))
    assert alone == size and count == 0 and gap == 0
    print(f"{size:6}   {len(states):2} states, {alone} read double     {count} read double      {gap} read double, {size + 1} slots built")

print("\ntwo counters that never go back, stored in 8 bits: after 255 comes 0 again")
for size in (3, 4, 5, 8):
    wrong = [n for n in range(1, 300) if (n % 256) % size != ((n - 1) % 256 % size + 1) % size]
    print(f"{size:6} places: " + (f"item 255 and item 256 both land on slot {wrong[0] % 256 % size}" if wrong else "always the next slot"))
    assert not wrong or wrong[0] == 256 and 255 % size == 0
    assert bool(wrong) == (256 % size != 0)
