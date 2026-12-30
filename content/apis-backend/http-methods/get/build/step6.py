# Step 6: break it. A look that writes "last seen" meets a copy that's for reading only. Run: python3 step6.py
import os, sqlite3, tempfile, threading
from step1 import House, open_house, send

folder = tempfile.TemporaryDirectory(); path = os.path.join(folder.name, "lots.db")
db = sqlite3.connect(path)
db.execute("create table lot (n integer primary key, title text, views integer)")
db.execute("insert into lot values (212, 'blue vase', 0)"); db.commit()
waiting, lock = {}, threading.Lock()                   # views that nobody has written down yet

class Copy(House):                                     # answers from a read-only copy, as a replica does
    way = "pure"
    def do_GET(self):
        copy = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        try:
            title = copy.execute("select title from lot where n = 212").fetchone()[0]
            if self.way == "writes": copy.execute("update lot set views = views + 1 where n = 212")
            if self.way == "notes":
                with lock: waiting[212] = waiting.get(212, 0) + 1
            self.answer(200, title)
        except sqlite3.OperationalError as error: self.answer(500, str(error))
        finally: copy.close()

if __name__ == "__main__":
    port = open_house(Copy)
    for Copy.way in ("pure", "writes", "notes"):
        replies = [send(port, "Ida", "GET", "/lots/212") for _ in range(50)]
        print(f"{Copy.way:<7} 50 looks -> {replies[0][0]} {replies[0][2]}")
    with lock: count = waiting.pop(212)                # once a second, in one go, on the primary
    db.execute("update lot set views = views + ? where n = 212", (count,)); db.commit()
    print("views written:", db.execute("select views from lot").fetchone()[0], "with 1 write")
    db.close(); folder.cleanup()
