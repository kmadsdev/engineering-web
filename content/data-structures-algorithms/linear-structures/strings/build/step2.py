# The guest list in three ways, with every moved byte. Run: python3 step2.py
from step1 import Text

GUESTS = ["Ana ", "Ben ", "Cleo ", "Dan ", "Emma ", "Felix ", "Greta ", "Henry "]


def new_rail_each_time(names):
    """text = text + name, in a language that copies: a new row of bytes for each name."""
    text, moved, steps = b"", 0, []
    for name in names:
        moved += len(text)
        text = text + name
        steps.append((len(text), len(text), moved))
    return text, steps


def with_text(names, capacity):
    text, steps = Text(capacity), []
    for name in names:
        text.add(name)
        steps.append((text.used, len(text.slots), text.moved))
    return text.bytes(), steps


if __name__ == "__main__":
    names = [g.encode() for g in GUESTS]
    total = sum(len(n) for n in names)
    ways = [new_rail_each_time(names), with_text(names, 16), with_text(names, total)]
    assert ways[0][0] == ways[1][0] == ways[2][0] == "".join(GUESTS).encode()
    print("              a new rail     twice as long  long enough")
    print("name   bytes  rail  moved    rail  moved    rail  moved")
    for i, guest in enumerate(GUESTS):
        a, b, c = (w[1][i] for w in ways)
        print("%-6s %5d %5d %6d %7d %6d %7d %6d" % (guest, a[0], a[1], a[2], b[1], b[2], c[1], c[2]))
    assert [w[1][-1][2] for w in ways] == [126, 41, 0]           # 4+8+13+17+22+28+34, then 13+28

    print("\nnames of 5 bytes   a new rail   twice as long   to set")
    for n in (40, 200, 10_000):
        five = [b"Cleo "] * n
        moved = 5 * n * (n - 1) // 2 if n > 200 else new_rail_each_time(five)[1][-1][2]
        assert moved == 5 * n * (n - 1) // 2
        print("%-16s %12s %15s %8s" % (format(n, ","), format(moved, ","),
              format(with_text(five, 16)[1][-1][2], ","), format(5 * n, ",")))
