import sqlite3, sys
from datetime import date, timedelta

db = sqlite3.connect(":memory:", check_same_thread=False)     # step 4 reads it from a second thread
db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, created_at TEXT)")
db.execute("CREATE INDEX orders_by_time ON orders (created_at, id)")

def add(first, last):                       # three orders a day, 4710 to 4712 are from 3 May
    for id in range(first, last + 1):
        day = date(2026, 5, 3) + timedelta(days=id // 3 - 1570)
        db.execute("INSERT INTO orders VALUES (?, ?)", (id, day.isoformat()))

def by_offset(skip, take=10):
    rows = db.execute("SELECT id FROM orders ORDER BY created_at DESC, id DESC LIMIT ? OFFSET ?", (take, skip))
    return [id for (id,) in rows]

add(3731, 4730)                             # 1,000 orders
if __name__ == "__main__":
    pages = [by_offset(0), by_offset(10)]
    add(4731, 4733)                                                         # three new ones
    pages.append(by_offset(20))
    db.execute("DELETE FROM orders WHERE id IN (4728, 4725, 4719)")         # three old ones go
    pages.append(by_offset(30))
    for number, page in enumerate(pages, 1): print(f"page {number}:", *page)
    seen = sum(pages, [])
    print(len(seen), "orders, twice:", sorted({id for id in seen if seen.count(id) > 1}),
          " never:", [id for id in range(4691, 4731) if id not in seen])
