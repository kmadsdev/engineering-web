# Step 6: a board that grows. In every round trip Oda counts what Eskil took, and makes room for twice as much.
# Run: python3 step6.py
def rounds(eskil, belt=120, room=10, most=300, n=7):
    """eskil and belt: bricks per round trip of two minutes. One row per round trip."""
    lying, record = 0, 0
    for number in range(1, n + 1):
        came = min(room - lying, belt)
        took = min(lying + came, eskil)
        lying += came - took
        yield number, room, came, took
        if took > record:                               # more than ever before
            record = took
            room = min(max(room, 2 * took), most)


if __name__ == "__main__":
    for name, eskil in (("Eskil is fast", 1000), ("Eskil lays 15 per round trip", 15)):
        print(name)
        print("  round   board   came up   he took")
        for row in rounds(eskil):
            print("  {:5} {:7} {:9} {:9}".format(*row))
        assert row[1:] == ((240, 120, 120) if eskil == 1000 else (30, 15, 15))
