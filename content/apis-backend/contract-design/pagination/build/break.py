import sys
from step1 import db
from step2 import START, after

def ids(rows): return [id for _, id in rows]

if "ties" in sys.argv:                      # the note says "3 May" and nothing else
    page = after(after(START)[-1])
    def by_day(compare, day):
        return ids(db.execute(f"SELECT created_at, id FROM orders WHERE created_at {compare} ? ORDER BY created_at DESC, id DESC LIMIT 10", (day,)))
    print("page 2 ends with", *ids(page)[-2:])
    print("page 3, created_at <  the note:", *by_day("<", page[-1][0])[:3], "...")
    print("page 3, created_at <= the note:", *by_day("<=", page[-1][0])[:3], "...")
    db.executemany("INSERT INTO orders VALUES (?, '2026-05-20')", [(id,) for id in range(5001, 5013)])      # an import: 12 orders, one time
    one, two = by_day("<=", "9999"), by_day("<=", "2026-05-20")
    print("after an import, <=: page 1", one[0], "to", one[-1], " page 2", two[0], "to", two[-1], " page 3 the same, for ever")
    assert one == two

if "moving" in sys.argv:                    # sorted by a time that changes: a customer edits order 4705
    db.execute("ALTER TABLE orders ADD COLUMN updated_at TEXT")
    db.execute("UPDATE orders SET updated_at = created_at")
    def walk(compare, direction, place, stop):
        seen = []
        while rows := db.execute(f"""SELECT updated_at, id FROM orders WHERE (updated_at, id) {compare} (?, ?)
                                     ORDER BY updated_at {direction}, id {direction} LIMIT 10""", place).fetchall():
            seen += ids(rows)
            place = rows[-1]
            if stop in ids(rows):
                db.execute("UPDATE orders SET updated_at = '2026-05-10' WHERE id = 4705")
        return seen.count(4705)
    print("newest first, edited before we get there: 4705 is read", walk("<", "DESC", START, 4711), "times")
    db.execute("UPDATE orders SET updated_at = created_at")
    print("oldest first, edited after we read it:    4705 is read", walk(">", "ASC", ("", 0), 4705), "times")
