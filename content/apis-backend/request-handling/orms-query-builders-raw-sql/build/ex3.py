# Exercise 3: a question asked while the pencil marks are still on the desk.   python3 ex3.py
import step4
from step1 import Db, Order

class Autoflush(step4.Session):
    def send(self, then=()):                             # one transaction, however often we flush
        try:
            if not self.db.con.in_transaction:
                self.db.run("BEGIN")
            self.flush()
            for sql in then: self.db.run(sql)
        except Exception:                                # nothing of a half flush may stay
            self.db.run("ROLLBACK")
            self.seen.clear()
            self.as_loaded.clear()
            raise
    def select(self, cls, rest="", *values):
        if any(self.changes(obj) for obj in self.seen.values()):
            self.send()                                  # first the pencil marks, then the question
        return super().select(cls, rest, *values)
    def commit(self):
        self.send(["COMMIT"])                            # step 4 begins by itself, so it can't be used here

for cls in (step4.Session, Autoflush):
    db = Db()
    session = cls(db)
    session.get(Order, 17).status = "packed"
    waiting = session.select(Order, "WHERE status = 'open'")
    print(f"{cls.__name__:9} {len(waiting)} orders are open, order 17 among them: {17 in [order.id for order in waiting]}")
    session.commit()
    print("          after the commit:", db.con.execute("SELECT status, version FROM orders WHERE id = 17").fetchone(), "in", len(db.log), "statements")
