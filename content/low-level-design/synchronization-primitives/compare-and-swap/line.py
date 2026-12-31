"""One cache line between two cores, step by step. Run: python3 line.py"""
TRIP, AT_HAND = 50, 5            # ns, set: the line comes from another core; a compare-and-swap on a line that is here

def events():
    """(time in ns, who, what, board, Baran's copy, Jovan's copy, who has the line alone)"""
    t = 0;            yield t, "both", "ask for the line, to read", 70, None, None, None
    t = TRIP;         yield t, "both", "each core has a copy and reads 70", 70, 70, 70, None
    t += TRIP;        yield t, "Baran", "has the line alone, Jovan's copy is struck out", 70, 70, None, "Baran"
    t += AT_HAND;     yield t, "Baran", "swap 70 for 75: done", 75, 75, None, "Baran"
    t += TRIP;        yield t, "Jovan", "has the line alone, Baran's copy is struck out", 75, None, 75, "Jovan"
    t += AT_HAND;     yield t, "Jovan", "swap 70 for 90: failed, there is a 75", 75, None, 75, "Jovan"
    t += AT_HAND;     yield t, "Jovan", "swap 75 for 90: done, the line was still here", 90, None, 90, "Jovan"

if __name__ == "__main__":
    print(" t (ns)  who    what                                            board  line")
    for t, who, what, board, b, j, alone in events():
        line = f"{alone}'s core alone" if alone else "both cores" if b else "in memory"
        print(f"{t:7}  {who:6} {what:47} {board:5}  {line}")
    assert t == 3 * TRIP + 3 * AT_HAND == 165 and board == 90
