# Step 3: the sender repeats itself. The names of the gifts are kept in the same transaction.
import sqlite3
from step1 import coins, money

gifts = [(f"gift-{n}", cents) for n, cents in enumerate(coins)]
log = gifts[:2501] + [gifts[2500]] + gifts[2501:9000] + [gifts[2500]] + gifts[9000:]    # gift-2500 lies there three times

def count(keep):
    """keep: for how many places a name is remembered. 0: no names at all."""
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE book (place INTEGER, total INTEGER)")
    db.execute("INSERT INTO book VALUES (0, 0)")
    db.execute("CREATE TABLE seen (name TEXT PRIMARY KEY, place INTEGER)")
    for start in range(0, len(log), 100):
        row = log[start:start + 100]
        db.execute("BEGIN")
        for place, (name, cents) in enumerate(row, start):
            new = db.execute("INSERT INTO seen VALUES (?, ?) ON CONFLICT DO NOTHING", (name, place)).rowcount if keep else 1
            if new:
                db.execute("UPDATE book SET total = total + ?", (cents,))
        db.execute("DELETE FROM seen WHERE place < ?", (start + len(row) - keep,))
        db.execute("UPDATE book SET place = ?", (start + len(row),))
        db.execute("COMMIT")                         # names, sum and place: one stroke
    return db.execute("SELECT total FROM book").fetchone()[0], db.execute("SELECT count(*) FROM seen").fetchone()[0]

if __name__ == "__main__":
    print(f"gift-2500 is worth {money(coins[2500])}. It stands at places 2,500, 2,501 and 9,001")
    for keep in (0, 1_000, len(log)):
        total, names = count(keep)
        print(f"names kept for {keep:6,} places: {names:6,} names at the end, sum off by {(total - sum(coins)) / 100:+.2f}")
    assert count(len(log))[0] == sum(coins)
