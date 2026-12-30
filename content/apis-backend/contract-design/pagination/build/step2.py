import sys
from step1 import add, db

def after(place, take=10):                  # place = (created_at, id) of the last order that was read
    return db.execute("""SELECT created_at, id FROM orders WHERE (created_at, id) < (?, ?)
                         ORDER BY created_at DESC, id DESC LIMIT ?""", (*place, take)).fetchall()

START = ("9999", 0)                         # newer than every order

if "plan" in sys.argv:                      # how does SQLite find each page?
    for name, query, values in (("OFFSET", "ORDER BY created_at DESC, id DESC LIMIT 10 OFFSET 20", ()),
                                ("keyset", "WHERE (created_at, id) < (?, ?) ORDER BY created_at DESC, id DESC LIMIT 10", START)):
        for step in db.execute("EXPLAIN QUERY PLAN SELECT created_at, id FROM orders " + query, values):
            print(f"{name}: {step[-1]}")
elif __name__ == "__main__":
    pages = [after(START)]
    pages.append(after(pages[-1][-1]))
    add(4731, 4733)
    if "4711" in sys.argv: db.execute("DELETE FROM orders WHERE id = 4711")     # the place itself goes
    pages.append(after(pages[-1][-1]))
    db.execute("DELETE FROM orders WHERE id IN (4728, 4725, 4719)")
    pages.append(after(pages[-1][-1]))
    for number, page in enumerate(pages, 1):
        print(f"page {number}:", *[id for _, id in page], " place:", page[-1])
