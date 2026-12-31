# Step 3: whoever sees an old note and a new one hangs up a copy of the new one before going on.
from step2 import WAY, ask, three, write

def read(copies, t):
    """Ask, take the highest number, repair the copies that are behind. Returns (done, note, repaired)."""
    t, answers = ask(copies, t)
    newest = max(note for _, note in answers)
    behind = [c for c, note in answers if note != newest]
    done = write(behind, t, *newest, need=len(behind)) if behind else t
    return done, newest, [c.name for c in behind]

if __name__ == "__main__":
    a, b, c = three()
    write([a, b, c], 0, 8, "18:00", need=2)
    start = 60_000                                               # C is back, with note 7
    for who, asked in [("Dev", [b, c]), ("Ulla", [c]), ("Dev again", [b, c])]:
        done, (number, words), repaired = read(asked, start)
        print(f"{who:9} asks {' + '.join(x.name for x in asked):5}  note {number}: {words}, after {done - start:.1f} ms",
              f" repaired: {', '.join(repaired) or 'nothing'}")
        start += 1000
    assert a.see(start) == b.see(start) == c.see(start) == (8, "18:00")
