"""Step 4: some money is promised already, and nobody may spend it twice. Run: python3 step4.py"""
import step1, step2, step3


class Ledger(step3.Ledger):
    def __init__(self):
        super().__init__()
        self.db.execute("CREATE TABLE hold (id INTEGER PRIMARY KEY, envelope TEXT, amount INTEGER, open INTEGER DEFAULT 1)")

    def available(self, envelope):
        return self.db.execute("""SELECT coalesce((SELECT amount FROM balance WHERE envelope = ?1), 0)
            - coalesce((SELECT sum(amount) FROM hold WHERE envelope = ?1 AND open), 0)""", (envelope,)).fetchone()[0]

    def reserve(self, envelope, amount):
        with self.all_or_nothing():                                # nobody else writes between check and insert
            if self.available(envelope) < amount:
                raise ValueError(f"{amount} wanted, {self.available(envelope)} available in {envelope}")
            return self.db.execute("INSERT INTO hold (envelope, amount) VALUES (?, ?)", (envelope, amount)).lastrowid

    def post(self, day, what, key=None, **sides):
        with self.all_or_nothing():
            number = super().post(day, what, key, **sides)
            for envelope in sides:                                 # an error here undoes the line
                held, = self.db.execute("SELECT coalesce(sum(amount), 0) FROM hold WHERE envelope = ? AND open", (envelope,)).fetchone()
                if held and self.available(envelope) < 0:
                    raise ValueError(f"{held} in {envelope} are promised: {what}")
            return number

    def spend(self, hold, day, what, amount):                      # may be less than was reserved
        with self.all_or_nothing():                                # the line and the end of the hold, together
            envelope, limit, is_open = self.db.execute("SELECT envelope, amount, open FROM hold WHERE id = ?", (hold,)).fetchone()
            if not is_open or amount > limit:
                raise ValueError(f"hold {hold} is closed or too small")
            self.db.execute("UPDATE hold SET open = 0 WHERE id = ?", (hold,))
            self.post(day, what, f"hold-{hold}", **{envelope: -amount, "spent": amount})


if __name__ == "__main__":
    camp = Ledger()
    step1.monday(camp)
    boat = camp.reserve("trips", 100)
    print("in the envelope", 170, "| available", camp.available("trips"))
    step2.attempt(camp.reserve, "trips", 90)
    step2.attempt(camp.post, "Mon", "Emil: a new stove", trips=-170, spent=170)
    camp.spend(boat, "Tue", "Lotte: boat", 95)
    print("available", camp.available("trips"))
    camp.show()
