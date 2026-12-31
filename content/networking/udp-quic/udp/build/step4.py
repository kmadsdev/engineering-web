# One flight, three readers: the board, the commentator's voice, the final list. Run: python3 step4.py, or python3 step4.py 200
import contextlib
import io
import sys

from step3 import race


def readers(landed, buffer):
    """For each note: played in time by the voice? And when is it readable if order is kept?"""
    ready = 0
    for n in sorted(landed):
        due = 20 * (n - 1) + 100 + buffer                   # a set delay behind the moment of speaking
        ready = max(ready, landed[n])                       # in order: nothing before its predecessor
        yield n, landed[n], landed[n] <= due, ready


if __name__ == "__main__":
    buffer = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    with contextlib.redirect_stdout(io.StringIO()):
        landed = race(["NOTE 7"], {"NOTE 1": 30})[1].notes
    rows = list(readers(landed, buffer))
    newest = 0
    print("note  lands  board     voice     in order  waited")
    for n, time, in_time, ready in sorted(rows, key=lambda r: r[1]):
        board = "shows it" if n > newest else "too old"
        newest = max(newest, n)
        if n < 4 or 6 <= n <= 9 or 16 <= n <= 18:
            print(f"{n:4}  {time:5}  {board:10}{'plays' if in_time else 'silence':8}{ready:10}{ready - time:8}")
    print("silent pieces:", sum(not r[2] for r in rows), " notes that waited for note 7:", sum(r[0] > 7 and r[3] > r[1] for r in rows))
