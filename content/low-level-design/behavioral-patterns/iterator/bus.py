# The school bus of Level 1: 40 seats, 28 children, and two of them change seats while somebody counts.
# Run: python3 bus.py     or: python3 bus.py all
import sys
from itertools import combinations

NAMES = ("Ada Anouk Basti Bela Cosmin Dunja Emil Fenna Gusti Hedda Ilja Jakob Kalle Liv "
         "Mirja Nuri Olga Piet Quinn Rosa Selma Tarek Ulla Valentin Wanda Xaver Yara Zeno").split()


def by_seat(bus, seats, after, change):
    """Walk from seat 1 to the last. Once seat `after` is done, `change` happens."""
    seen = []
    for seat in range(1, seats + 1):
        if seat in bus:
            seen.append(bus[seat])
        if seat == after:
            change(bus)
    return seen


def by_name(bus, names, after, change):
    """Call name after name. Whoever is on the bus answers, from any seat."""
    seen = []
    for number, name in enumerate(names, 1):
        if name in bus.values():
            seen.append(name)
        if number == after:
            change(bus)
    return seen


def move(start, end):
    def change(bus):
        bus[end] = bus.pop(start)
    return change


def morning():
    others = [n for n in NAMES if n not in ("Mirja", "Valentin")]
    bus = {5: "Valentin", 26: "Mirja"}
    for seat in range(1, 29):
        if seat not in bus:
            bus[seat] = others.pop(0)
    assert sorted(bus.values()) == NAMES and len(NAMES) == 28
    seen = by_seat(bus, 40, 16, move(5, 33))
    print("first count: ", len(seen), "  twice:", [n for n in NAMES if seen.count(n) == 2])
    seen = by_seat(bus, 40, 16, move(26, 5))
    print("second count:", len(seen), "  never:", [n for n in NAMES if n not in seen])
    seen = by_name(bus, NAMES, 16, move(33, 26))
    print("by name:     ", len(seen), "  wrong:", [n for n in NAMES if seen.count(n) != 1])


def all_moves(seats=7):
    """1 to 6 children on 7 seats, in every arrangement. One moves to any free seat, after any seat."""
    moves, seat = 0, {"twice": 0, "never": 0}
    name_wrong = 0
    for n in range(1, seats):
        names = NAMES[:n]
        for taken in combinations(range(1, seats + 1), n):
            for start in taken:
                for end in set(range(1, seats + 1)) - set(taken):
                    for after in range(seats + 1):
                        moves += 1
                        bus = dict(zip(taken, names))
                        if after == 0:
                            move(start, end)(bus)
                        seen = by_seat(bus, seats, after, move(start, end))
                        seat["twice"] += len(seen) > n
                        seat["never"] += len(seen) < n
                        bus = dict(zip(taken, names))
                        if after == 0:
                            move(start, end)(bus)
                        name_wrong += by_name(bus, names, after, move(start, end) if after <= n else None) != names
    print(f"{moves:,} moves of one child on a bus with {seats} seats")
    print(f"by seat: one counted twice in {seat['twice']:,}, one never counted in {seat['never']:,}")
    print(f"by name: wrong in {name_wrong}")
    border = sum(s * (seats - s) for s in range(seats + 1))      # free or taken: the other 5 seats
    assert seat["twice"] == seat["never"] == border * 2 ** (seats - 2) == 1792 and moves == 10752


if sys.argv[1:] == ["all"]:
    all_moves()
elif sys.argv[1:]:
    sys.exit("Say nothing, or: all")
else:
    morning()
