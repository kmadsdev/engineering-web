# Step 2: 24 servers get the new program one by one. The column changes in one step: at the start, in the middle or at the end
import sqlite3
SERVERS, ROWS = 24, 200
FIRST = "substr(name, 1, instr(name || ' ', ' ') - 1)"          # everything before the first space
LAST = "substr(name, instr(name || ' ', ' ') + 1)"              # everything after it

def table():
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT)")
    db.executemany("INSERT INTO customers VALUES (?, ?)", [(n, f"Ana Maria Silva-{n}") for n in range(ROWS)])
    return db

def in_one_step(db):
    db.execute("ALTER TABLE customers ADD COLUMN first_name TEXT")
    db.execute("ALTER TABLE customers ADD COLUMN last_name TEXT")
    db.execute(f"UPDATE customers SET first_name = {FIRST}, last_name = {LAST}")
    db.execute("ALTER TABLE customers DROP COLUMN name")

READ = {"old": "SELECT name FROM customers WHERE id = ?",
        "new": "SELECT first_name || ' ' || last_name FROM customers WHERE id = ?"}

def rollout(change_at):                                         # returns the failed requests of each turn
    db, servers, failed = table(), ["old"] * SERVERS, []
    for turn in range(SERVERS):                                 # one turn = 15 seconds, then the next server is new
        if turn == change_at: in_one_step(db)
        failed.append(0)
        for number, version in enumerate(servers):              # each server answers one request per turn
            try: db.execute(READ[version], (number,)).fetchone()
            except sqlite3.OperationalError: failed[-1] += 1
        servers[turn] = "new"
    return failed

if __name__ == "__main__":
    for name, turn in (("at the start", 0), ("in the middle", 12), ("at the end", 24)):
        failed = rollout(turn)
        print(f"{name:14}{sum(failed):4} of {SERVERS * SERVERS} requests fail = {100 * sum(failed) / SERVERS ** 2:4.1f} %   first turns {failed[:3]}, last turns {failed[-3:]}")
    assert sum(rollout(0)) == 24 * 25 / 2 and sum(rollout(24)) == 23 * 24 / 2
