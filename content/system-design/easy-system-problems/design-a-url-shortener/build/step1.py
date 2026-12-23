# Step 1: a numbered book. The number of the line becomes the name.
import sqlite3

DIGITS = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

def base62(n, width=0):                      # 812 -> "D6"
    name = ""
    while n or len(name) < width:
        n, rest = divmod(n, 62)
        name = DIGITS[rest] + name
    return name

def number(name):                            # "D6" -> 812
    n = 0
    for char in name:
        n = n * 62 + DIGITS.index(char)      # an unknown character raises ValueError
    return n

def open_book(path=":memory:"):
    db = sqlite3.connect(path, timeout=60, check_same_thread=False)
    db.execute("CREATE TABLE IF NOT EXISTS links (n INTEGER PRIMARY KEY, url TEXT NOT NULL)")
    return db

def shorten(db, url):
    with db:                                 # one commit
        return base62(db.execute("INSERT INTO links (url) VALUES (?)", (url,)).lastrowid)

def resolve(db, name):
    row = db.execute("SELECT url FROM links WHERE n = ?", (number(name),)).fetchone()
    return row and row[0]

if __name__ == "__main__":
    db = open_book()
    db.execute("INSERT INTO links VALUES (811, 'https://example.com/the-box-before')")
    name = shorten(db, "https://example.com/nowak/mill-lane-4")
    print("new name    ", name, "=", number(name))
    print("looked up   ", resolve(db, name))
    print("unknown name", resolve(db, "D7"))
    print("largest name of 7 characters", f"{number('zzzzzzz'):,}")
