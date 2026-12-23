"""Answers to the exercises. Run: python3 answers.py 1   or 2, 3, 4"""
import os, re, sqlite3, sys, tempfile, threading, time
import step1 as shop

def one():                                                  # 25 engineers, a release takes 45 min
    rate, mean = 25 * 1.5 / 2400, 45 + 0.05 * 120
    square = 0.95 * 45**2 + 0.05 * 165**2
    busy = rate * mean
    print(f"busy {busy:.0%}, wait {rate * square / (2 * (1 - busy)):.0f} min, full with {2400 / mean / 1.5:.0f} engineers")

def two():                                                  # five customers at once, the bank takes 160 ms
    bank = lambda *_: time.sleep(0.16)
    def outside(db):
        bank()
        shop.place_order(db, "stove", 4900)
    def inside(db):
        shop.place_order(db, "stove", 4900, also=bank)
    for title, order in (("bank before BEGIN", outside), ("bank inside the transaction", inside)):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "shop.db")
            shop.connect(path).execute("INSERT INTO stock VALUES ('stove', 9)")
            def customer():
                db = shop.connect(path)
                order(db)
                db.close()
            crowd = [threading.Thread(target=customer) for _ in range(5)]
            began = time.perf_counter()
            for c in crowd: c.start()
            for c in crowd: c.join()
            print(f"{title:28} five orders after {time.perf_counter() - began:.1f} s")

def three():                                                # the program dies after the bank has said yes
    with tempfile.TemporaryDirectory() as folder:
        db = shop.connect(os.path.join(folder, "shop.db"))
        bank = sqlite3.connect(os.path.join(folder, "bank.db"), isolation_level=None)
        db.execute("INSERT INTO stock VALUES ('stove', 5)")
        db.execute("CREATE TABLE attempts (id INTEGER PRIMARY KEY, state TEXT)")
        bank.execute("CREATE TABLE holds (attempt INTEGER PRIMARY KEY, cents INTEGER)")

        def buy(number, dies=False):
            db.execute("INSERT INTO attempts VALUES (?, 'begun')", (number,))
            bank.execute("INSERT INTO holds VALUES (?, 4900)", (number,))
            if dies:
                return                                      # from here on nobody works on it
            def sold(db, order):                            # in the same transaction as the order
                if db.execute("UPDATE attempts SET state = 'sold' WHERE id = ? AND state = 'begun'", (number,)).rowcount == 0:
                    raise RuntimeError("the timer was quicker")
            shop.place_order(db, "stove", 4900, also=sold)

        def timer():                                        # a real one leaves attempts of the last 15 min alone
            for (number,) in db.execute("SELECT id FROM attempts WHERE state = 'begun'").fetchall():
                db.execute("UPDATE attempts SET state = 'giving back' WHERE id = ? AND state = 'begun'", (number,))
            for (number,) in db.execute("SELECT id FROM attempts WHERE state = 'giving back'").fetchall():
                bank.execute("DELETE FROM holds WHERE attempt = ?", (number,))      # twice does no harm
                db.execute("UPDATE attempts SET state = 'given back' WHERE id = ?", (number,))

        def look(when):
            print(f"{when:17} attempts {db.execute('SELECT * FROM attempts').fetchall()}  bank holds {bank.execute('SELECT * FROM holds').fetchall()}")
        buy(5000)
        buy(5001, dies=True)
        look("after the crash:")
        timer()
        look("after the timer:")
        print("stoves, orders, payments:", shop.count(db))

def four():                                                 # the same work without a pattern
    print(" spaces     pattern    rstrip")
    for n in (5_000, 10_000, 20_000):
        text, took = "nice stove" + " " * n + "!", []
        for cut in (lambda: re.sub(r"\s+$", "", text), text.rstrip):
            began = time.perf_counter()
            assert cut() == text
            took.append((time.perf_counter() - began) * 1000)
        print(f"{n:7,} {took[0]:8,.0f} ms {took[1]:6.0f} ms")

globals()[{"1": "one", "2": "two", "3": "three", "4": "four"}[sys.argv[1]]]()
