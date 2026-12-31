"""Exercise 4: a record in one statement, without a version and without a loop. Run: python3 exercise4.py"""
import sqlite3
db = sqlite3.connect(":memory:", isolation_level=None)
db.execute("CREATE TABLE board (id INTEGER PRIMARY KEY, value INTEGER)")
for first, second in ((75, 90), (90, 75)):
    db.execute("INSERT OR REPLACE INTO board VALUES (1, 70)")
    rows = [db.execute("UPDATE board SET value = ? WHERE id = 1 AND value < ?", (mine, mine)).rowcount for mine in (first, second)]
    print(f"{first}, then {second}: rows changed {rows}, the board says", db.execute("SELECT value FROM board").fetchone()[0])
    assert db.execute("SELECT value FROM board").fetchone() == (90,)
