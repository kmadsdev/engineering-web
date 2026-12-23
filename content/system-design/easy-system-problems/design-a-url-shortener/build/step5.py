# Step 5: numbers that nobody can count, and names that people choose.
import hashlib, hmac, sqlite3
import step2
from step1 import base62, number

NAMES = 62 ** 7                              # 3,521,614,606,208
HALF = 21                                    # 42 bits in two halves: 2**42 is just above NAMES
MASK = 2 ** HALF - 1
SECRET = b"curto-28225"

def mix(r, half):                            # a keyed hash, cut to 21 bits
    h = hmac.new(SECRET, bytes([r]) + half.to_bytes(3, "big"), hashlib.sha256)
    return int.from_bytes(h.digest()[:4], "big") & MASK

def shuffle(n):
    while True:
        left, right = n >> HALF, n & MASK
        for r in range(8):
            left, right = right, left ^ mix(r, right)
        n = left << HALF | right
        if n < NAMES:                        # above the last name: shuffle once more
            return n

def unshuffle(n):
    while True:
        left, right = n >> HALF, n & MASK
        for r in reversed(range(8)):
            left, right = right ^ mix(r, left), left
        n = left << HALF | right
        if n < NAMES:
            return n

def choose(db, alias, url):                  # the unique column decides who was first
    if len(alias) == 7:
        return "refused: 7 characters belong to the counter"
    try:
        with db:
            db.execute("INSERT INTO aliases VALUES (?, ?)", (alias, url))
        return "yours"
    except sqlite3.IntegrityError:
        return "taken"

def shorten(db, url):
    with db:
        n = db.execute("INSERT INTO links (url) VALUES (?)", (url,)).lastrowid
    return base62(shuffle(n), 7)

def resolve(db, name):                       # 7 characters: from the counter. Everything else: an alias
    if len(name) == 7:
        row = db.execute("SELECT url FROM links WHERE n = ?", (unshuffle(number(name)),)).fetchone()
    else:
        row = db.execute("SELECT url FROM aliases WHERE alias = ?", (name,)).fetchone()
    return row and row[0]

if __name__ == "__main__":
    for n in (812, 813, 814, 18_260_734_648):
        name = base62(shuffle(n), 7)
        assert unshuffle(number(name)) == n
        print(f"{n:>14,} -> {name} -> {unshuffle(number(name)):,}")
    step2.shorten, step2.resolve = shorten, resolve      # the window learns the new names
    server = step2.start()
    db = server.db
    db.execute("CREATE TABLE aliases (alias TEXT PRIMARY KEY, url TEXT NOT NULL)")
    for baker, alias in (("Pohl", "BREAD"), ("Adam", "BREAD"), ("Adam", "bread"), ("Adam", "BAKERY1")):
        print(f"Baker {baker} wants {alias:8}", choose(db, alias, f"https://example.com/{baker.lower()}"))
    url = "https://example.com/nowak/mill-lane-4"
    step2.talk(server, f"POST /links HTTP/1.1\nHost: x\nContent-Length: {len(url)}\n\n{url}")
    for name in ("TTTJAF1", "BREAD", "D6"):
        answer = step2.talk(server, f"GET /{name} HTTP/1.1\nHost: x\n\n").split("\r\n")
        print(f"GET /{name:8}", answer[0][9:], *[line for line in answer if line.startswith("Location")])
