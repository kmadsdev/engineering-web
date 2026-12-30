# Step 4: pencil, evening round, and the number on the card.   python3 step4.py
import sqlite3
import step3
from step1 import Customer, Db, Order

class Stale(Exception):
    pass

class Session(step3.Session):
    def __init__(self, db):
        super().__init__(db)
        self.as_loaded = {}                      # a photo of each row, taken when it was loaded
    def make(self, cls, row):
        self.as_loaded.setdefault((cls, row[0]), row)
        return super().make(cls, row)
    def changes(self, obj):                      # dirty checking: compare the object with its photo
        old = self.as_loaded[type(obj), obj.id]
        return {name: getattr(obj, name) for name, was in zip(obj.columns, old) if getattr(obj, name) != was}
    def flush(self):                             # now the pencil marks become statements
        for obj in self.seen.values():
            changed = self.changes(obj)
            if changed:
                self.write(obj, changed)
    def write(self, obj, changed):
        sets = "".join(f"{name} = ?, " for name in changed)
        done = self.db.run(f"UPDATE {obj.table} SET {sets}version = version + 1 WHERE id = ? AND version = ?",
                           *changed.values(), obj.id, obj.version)
        if done.rowcount == 0:                   # somebody else was here since we loaded it
            raise Stale(f"{obj.table} {obj.id}: version {obj.version} is gone")
        obj.version += 1
        self.as_loaded[type(obj), obj.id] = tuple(getattr(obj, name) for name in obj.columns)
    def commit(self):
        self.db.run("BEGIN")
        try:
            self.flush()
            self.db.run("COMMIT")
        except Exception:
            self.db.run("ROLLBACK")
            self.seen.clear()                    # the objects no longer match the rows: load them again
            self.as_loaded.clear()
            raise

if __name__ == "__main__":
    db = Db()
    session = Session(db)
    order = session.get(Order, 17)
    order.status = "packed"
    print("changed:", session.changes(order), "| statements so far:", len(db.log))
    session.commit()
    print("\n".join(db.log[1:]))

    print("--- a customer cancels between load and commit")
    session = Session(db)
    order = session.get(Order, 18)
    db.con.execute("UPDATE orders SET status = 'cancelled', version = version + 1 WHERE id = 18")
    order.status = "packed"
    try:
        session.commit()
    except Stale as error:
        print("Stale:", error)
    status = db.con.execute("SELECT status FROM orders WHERE id = 18").fetchone()[0]
    print("in the database:", status)
    assert status == "cancelled"

    print("--- a typing mistake is noticed late")
    order = Session(db).get(Order, 19)
    order.status = "pakced"
    print("line with the mistake: passed")
    try:
        order.session.commit()
    except sqlite3.IntegrityError as error:
        print("commit:", error)
