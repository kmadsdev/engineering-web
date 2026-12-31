# The place in your own database: the whole recipe, on SQLite. PostgreSQL takes the same SQL, with its driver's way to pass values.
import sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)
db.executescript("""
CREATE TABLE sums  (town text PRIMARY KEY, total bigint NOT NULL);     -- in cents
CREATE TABLE place (part int  PRIMARY KEY, next  bigint NOT NULL);     -- one row per partition
INSERT INTO place VALUES (0, 4300), (1, 3900) ON CONFLICT DO NOTHING;  -- once: where each partition begins. A new job says 0
""")

def start(part):
    row = db.execute("SELECT next FROM place WHERE part = ?", (part,)).fetchone()
    if row is None:
        raise SystemExit(f"partition {part} has no place. Stop, and let a person decide")
    return row[0]                                    # now tell the broker's client to jump there: seek

def save(part, began, gifts):
    """gifts: (offset, town, cents), in order. began: where this copy found the place. False: somebody else was faster.
    On an error of the database let the program end: the open transaction is then taken back, sum and place together."""
    if not gifts:
        return True                                  # an empty row moves nothing
    towns = {}
    for _, town, cents in gifts:                     # first the work that can fail, then BEGIN
        towns[town] = towns.get(town, 0) + cents
    upto = gifts[-1][0] + 1                          # the last offset plus one. Never count: offsets have holes
    db.execute("BEGIN")
    moved = db.execute("UPDATE place SET next = ? WHERE part = ? AND next = ?", (upto, part, began)).rowcount
    if moved != 1:
        db.execute("ROLLBACK")
        return False                                 # don't try again: ask for the place, or end
    for town in sorted(towns):                       # everybody takes the towns in the same order
        db.execute("INSERT INTO sums VALUES (?, ?) ON CONFLICT (town) DO UPDATE SET total = sums.total + excluded.total",
                   (town, towns[town]))
    db.execute("COMMIT")
    return True

if __name__ == "__main__":
    row = [(4300, "Birch", 20), (4301, "Alder", 100), (4303, "Birch", 20)]    # 4302 is a hole
    began = start(0)
    print("saved:", save(0, began, row), "| the same row from a second copy:", save(0, began, row))
    print("place:", start(0), "| sums:", dict(db.execute("SELECT * FROM sums ORDER BY town")))
