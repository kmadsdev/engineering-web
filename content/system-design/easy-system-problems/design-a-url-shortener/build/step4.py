# Step 4: two clerks are two processes. Run: python3 step4.py race   or   python3 step4.py ranges
import multiprocessing as mp, os, sys, tempfile
from step1 import open_book

def careless(path, clerk, both, out):        # look at the last number, add one, write
    db = open_book(path)
    last = db.execute("SELECT max(n) FROM links").fetchone()[0]
    both.wait()                              # the other clerk is looking too
    try:
        with db:
            db.execute("INSERT INTO links VALUES (?, ?)", (last + 1, clerk))
        out.put((clerk, last + 1, "written"))
    except Exception as e:
        out.put((clerk, last + 1, f"refused: {e}"))

def take_block(db, size):                    # the only moment in which clerks need each other
    with db:                                 # UPDATE locks the book until the commit
        db.execute("UPDATE counter SET next = next + ?", (size,))
        end = db.execute("SELECT next FROM counter").fetchone()[0]
    return range(end - size, end)

def careful(path, clerk, both, out, links=2500, size=1000):
    db = open_book(path)
    both.wait()
    numbers, blocks = iter(()), 0
    for _ in range(links):
        n = next(numbers, None)
        if n is None:                        # the drawer is empty
            numbers, blocks = iter(take_block(db, size)), blocks + 1
            n = next(numbers)
        with db:
            db.execute("INSERT INTO links VALUES (?, ?)", (n, clerk))
    out.put((clerk, blocks, links, len(list(numbers))))

if __name__ == "__main__":
    path = os.path.join(tempfile.mkdtemp(), "book.db")
    db = open_book(path)
    with db:
        db.execute("INSERT INTO links VALUES (811, 'the box before')")
        db.execute("CREATE TABLE counter (next INTEGER)")
        db.execute("INSERT INTO counter VALUES (1001)")
    both, out = mp.Barrier(2), mp.Queue()
    work = careless if sys.argv[1] == "race" else careful
    clerks = [mp.Process(target=work, args=(path, name, both, out)) for name in ("Vera", "Oskar")]
    for c in clerks: c.start()
    results = sorted((out.get() for _ in clerks), key=lambda r: r[-1] == "written", reverse=True)
    for c in clerks: c.join()
    if work is careless:
        for _, n, what in results:           # which clerk is first differs from run to run
            print(f"a clerk wants {n}: {what}")
    else:
        for clerk, blocks, links, left in sorted(results):
            print(f"{clerk:5} wrote {links:,} links, asked for {blocks} blocks, {left} numbers left in the drawer")
        rows, names = db.execute("SELECT count(*), count(DISTINCT n) FROM links WHERE n > 1000").fetchone()
        print(f"{rows:,} links, {names:,} different numbers, highest {db.execute('SELECT max(n) FROM links').fetchone()[0]:,}")
