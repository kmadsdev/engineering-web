# Exercise 3: an export that crashes anywhere and still writes every row once.
# Run: python3 ex3.py
import sqlite3

ROWS = [(name, number) for name in ("Ada", "Liv", "Mirja", "Zeno") for number in (1, 2, 3)]


class Crash(Exception):
    pass


def export(db, crash_at, together, page=5):
    """Goes on behind the bookmark. Line `crash_at` of all writing steps is never reached."""
    steps = 0

    def step(*sql):
        nonlocal steps
        steps += 1
        if steps == crash_at:
            raise Crash
        return db.execute(*sql)

    while True:
        last = db.execute("SELECT name, number FROM bookmark").fetchone()
        rows = db.execute("SELECT name, number FROM booking WHERE (name, number) > (?, ?) "
                          "ORDER BY name, number LIMIT ?", (*last, page)).fetchall()
        if not rows:
            return steps
        if together:
            step("BEGIN")
        for row in rows:
            step("INSERT INTO file VALUES (?, ?)", row)
        step("UPDATE bookmark SET name = ?, number = ?", rows[-1])
        if together:
            step("COMMIT")


def play(crash_at, together):
    db = sqlite3.connect(":memory:", isolation_level=None)
    for table in ("booking", "file", "bookmark"):
        db.execute(f"CREATE TABLE {table} (name TEXT, number INTEGER)")
    db.executemany("INSERT INTO booking VALUES (?, ?)", ROWS)
    db.execute("INSERT INTO bookmark VALUES ('', 0)")
    try:
        steps = export(db, crash_at, together)
    except Crash:
        if db.in_transaction:
            db.execute("ROLLBACK")          # what a database does by itself after a real crash
        steps = export(db, 0, together)
    return steps, db.execute("SELECT * FROM file ORDER BY name, number").fetchall() == ROWS


for together in (False, True):
    steps, _ = play(0, together)
    right = sum(play(n, together)[1] for n in range(1, steps + 1))
    print(f"bookmark {'with' if together else 'after'} the rows: {right} of {steps} crashes leave a correct file")
