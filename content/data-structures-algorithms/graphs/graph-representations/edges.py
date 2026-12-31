"""The house as a table of pairs in SQLite: which question finds its rows, and which reads everything? Run: python3 edges.py"""
import sqlite3
KEYS = [(3, 6), (0, 4), (7, 2), (2, 0), (6, 5), (3, 1), (1, 3), (4, 6), (0, 1), (2, 5), (6, 7), (3, 4)]
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE keys (holder INTEGER, door INTEGER, PRIMARY KEY (holder, door)) WITHOUT ROWID")
db.executemany("INSERT INTO keys VALUES (?, ?)", KEYS)

def ask(sql):
    plan = db.execute("EXPLAIN QUERY PLAN " + sql).fetchall()
    print(sql, "\n   answer", [r[0] for r in db.execute(sql)], "| plan:", plan[0][3])

ask("SELECT door FROM keys WHERE holder = 3")
ask("SELECT holder FROM keys WHERE door = 2")
db.execute("CREATE INDEX back ON keys (door, holder)")
print("CREATE INDEX back ON keys (door, holder)")
ask("SELECT holder FROM keys WHERE door = 2")
