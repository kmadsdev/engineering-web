# Step 4: a cancellation that comes first leaves a marker, and the booking that comes later is refused. A no is kept too.
import sys
import tempfile
import step3

class Company(step3.Company):
    def do(self, key):
        first = "refused" if self.says_no else "done"       # only the first answer to a key counts
        self.db.execute("INSERT INTO work VALUES (?, ?) ON CONFLICT (key) DO NOTHING", (key, first))
        step3.point()
        return "yes" if self.state(key) == "done" else "no"

    def undo(self, key):
        self.db.execute("INSERT INTO work VALUES (?, 'canceled') ON CONFLICT (key) DO UPDATE SET state = 'undone' "
                        "WHERE work.state = 'done'", (key,))
        step3.point()
        return "undone"

    def state(self, key):
        row = self.db.execute("SELECT state FROM work WHERE key = ?", (key,)).fetchone()
        return row[0] if row else "nothing"

if __name__ == "__main__" and len(sys.argv) > 1:
    step3.main(Company)
elif __name__ == "__main__":
    for step, kind in ("step3", step3.Company), ("step4", Company):
        with tempfile.TemporaryDirectory() as folder:
            hotel, key = kind(folder, "hotel"), "trip-311/hotel"
            print(step + ".py")
            print("  the cancellation arrives:", hotel.undo(key))
            print("  the booking arrives:     ", hotel.do(key))
            print("  in the hotel's book:     ", Company.state(hotel, key))
