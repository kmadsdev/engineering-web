# Steps 1 and 2 as one SQL query, in SQLite.
import sqlite3
from step2 import *
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE bill(account, tag, what, cents)")
db.execute("CREATE TABLE teams(team, weeks)")
db.executemany("INSERT INTO bill VALUES (?,?,?,?)", [(r["account"], r["tag"], r["what"], r["cents"]) for r in read()])
db.executemany("INSERT INTO teams VALUES (?,?)", WEEKS.items())
SQL = """
WITH owned AS (
  SELECT COALESCE(a.team, t.team) AS team, SUM(b.cents) AS cents
  FROM bill b
  LEFT JOIN teams a ON a.team = b.account
  LEFT JOIN teams t ON t.team = b.tag
  GROUP BY 1)
SELECT o.team, o.cents / 100.0,
       (SELECT cents FROM owned WHERE team IS NULL) * k.weeks / 100.0 / (SELECT SUM(weeks) FROM teams)
FROM owned o JOIN teams k USING (team) ORDER BY 2 DESC"""
rows = db.execute(SQL).fetchall()
for team, own, pot in rows: print(f"{team:9}{own:9.2f}{pot:8.2f}{own + pot:9.2f}")
assert round(sum(own + pot for _, own, pot in rows) * 100) == INVOICE
