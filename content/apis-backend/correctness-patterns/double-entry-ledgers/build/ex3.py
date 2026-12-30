"""Exercise 3: a closed day takes no more lines. Run: python3 ex3.py"""
import step1, step2, step5


class Ledger(step5.Ledger):
    def post(self, day, what, key=None, **sides):
        with self.all_or_nothing():                                # a close can't slip in between
            if self.db.execute("SELECT 1 FROM closed WHERE day = ?", (day,)).fetchone():
                raise ValueError(f"{day} is closed, use today and name the old day in the text")
            return super().post(day, what, key, **sides)


camp = Ledger()
step1.monday(camp)
camp.close("Mon")
step2.attempt(camp.post, "Mon", "Emil: a forgotten receipt", food=-10, spent=10)
step2.attempt(camp.post, "Tue", "Emil: a forgotten receipt of Mon", food=-10, spent=10)
camp.check()
camp.show()
