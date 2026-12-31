"""Step 5: the same sentence with a version, in a database file and two programs. Run: python3 step5.py, or step5.py blind"""
import os, sqlite3, subprocess, sys, tempfile

def connect(path):
    return sqlite3.connect(path, timeout=30, isolation_level=None)      # each statement is a transaction of its own

def look(db):
    return db.execute("SELECT value, version FROM board WHERE id = 1").fetchone()

blind = "blind" in sys.argv                                             # the broken variant: it believes everything
belief = "? IS NOT NULL" if blind else "version = ?"
def swap(db, version, value):                                           # True: written. False: somebody was faster
    return db.execute("UPDATE board SET value = ?, version = version + 1 WHERE id = 1 AND " + belief,
                      (value, version)).rowcount == 1

def add_one(db):
    tries = 1
    while True:
        value, version = look(db)
        if swap(db, version, value + 1): return tries
        tries += 1

if sys.argv[-1].endswith("arcade.db"):                                  # one of the two programs
    db = connect(sys.argv[-1])
    for _ in range(300): add_one(db)
    sys.exit()

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "arcade.db")
    baran, jovan = connect(path), connect(path)
    baran.execute("CREATE TABLE board (id INTEGER PRIMARY KEY, value INTEGER, version INTEGER)")
    baran.execute("INSERT INTO board VALUES (1, 70, 6)")
    b, j = look(baran), look(jovan)
    print("both read value and version:", b, j)
    print("Jovan, 90 if it's still version 6:", swap(jovan, j[1], 90))
    print("Baran, 75 if it's still version 6:", swap(baran, b[1], 75))
    print("Baran reads again:", look(baran))
    for _ in range(10 if blind else 1):                                 # blind: until both really met
        baran.execute("UPDATE board SET value = 0, version = 0")
        programs = [subprocess.Popen([sys.executable, __file__, *sys.argv[1:], path]) for _ in range(2)]
        assert [p.wait(timeout=60) for p in programs] == [0, 0]
        value, version = look(baran)
        if value < version: break
    if blind: print("two programs added 1 to a counter, 300 times each:", "some are lost" if value < version == 600 else "none lost this time")
    else:
        print("two programs added 1 to a counter, 300 times each:", (value, version))
        assert (value, version) == (600, 600)
    baran.close(); jovan.close()
