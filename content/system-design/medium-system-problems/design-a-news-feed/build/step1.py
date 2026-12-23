# Step 1: ask everybody. No trays yet. Run: python3 step1.py
import sqlite3
db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE post(id INTEGER PRIMARY KEY, author TEXT, text TEXT, hour REAL DEFAULT 0);
CREATE INDEX by_author ON post(author, id);
CREATE TABLE follow(who TEXT, whom TEXT, PRIMARY KEY(who, whom));
CREATE INDEX by_whom ON follow(whom, who);""")

def follow(who, *whom):
    db.executemany("INSERT OR IGNORE INTO follow VALUES(?, ?)", [(who, w) for w in whom])

def write(author, text, hour=0):
    return db.execute("INSERT INTO post(author, text, hour) VALUES(?, ?, ?)", (author, text, hour)).lastrowid

def ask_everybody(who, n=3):
    return db.execute("""SELECT p.id, p.author, p.text FROM follow f JOIN post p ON p.author = f.whom
                         WHERE f.who = ? ORDER BY p.id DESC LIMIT ?""", (who, n)).fetchall()

def show(rows):
    for r in rows: print("  ", *r[:3])

follow("Rui", "Ana", "Bia", "Caio", "Lua")
follow("Eva", "Ana", "Lua")
db.execute("INSERT INTO post VALUES(508, 'Bia', 'The library has new chairs', -30)")      # so that Ana gets 512
OLD = [("Bia", "Fresh bread at ten", -9), ("Caio", "Who buys my car?", -7), ("Bia", "The bridge is closed", -3)]
NEW = [("Ana", "Sunrise over the harbor", 0), ("Lua", "Concert tonight, on the square", 0)]

if __name__ == "__main__":
    for p in OLD + NEW: write(*p)
    print("Rui's feed"); show(ask_everybody("Rui"))
