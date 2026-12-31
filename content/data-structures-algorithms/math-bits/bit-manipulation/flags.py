# How a database searches a column of flags: python3 flags.py
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE members (id INTEGER PRIMARY KEY, name TEXT, flags INTEGER NOT NULL)")
db.executemany("INSERT INTO members (name, flags) VALUES (?, ?)", ((f"m{i}", i % 4 | (4 if i % 1000 == 0 else 0)) for i in range(10_000)))
db.execute("CREATE INDEX by_flags ON members (flags)")
def plan(where):
    how = db.execute(f"EXPLAIN QUERY PLAN SELECT name FROM members WHERE {where}").fetchone()[3]
    print(f"{where:16} {how}")
plan("flags = 4")
plan("flags & 4 <> 0")
db.execute("CREATE INDEX paused ON members (id) WHERE flags & 4 <> 0")
plan("flags & 4 <> 0")
