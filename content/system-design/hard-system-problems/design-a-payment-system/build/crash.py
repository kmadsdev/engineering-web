# The program dies at each of nine places. What do the book and the bank say, and what does recover() make of it?
import step4
from bank import Bank, Silence

class Fog(Bank):                                                # the slip or the answer is lost for certain
    def __init__(self, how): super().__init__(silent=0); self.how = how
    def pay(self, number, cents):
        if self.how == "lost": raise Silence
        answer = self.receive(number, cents)
        if self.how == "answer lost": raise Silence
        return answer

PLACES = [(1, "", "before the line is in the book"), (2, "", "line written, call not made"),
          (3, "answer lost", "after 30 s of silence"), (4, "", "answer here, not written down"),
          (5, "", "all saved, shop not told"), (6, "", "shop told, not noted"),
          (7, "answer lost", "after the question"), (8, "lost", "after the cancel"),
          (9, "answer lost", "\"take it back\" noted, not sent")]
print(f"{'':2}{'dies':32}{'book':9}{'bank':12}{'then':10}{'entries':>7}{'told':>6}")
for place, how, words in PLACES:
    db, bank, shop = step4.open_books(), Fog(how), step4.Shop()
    step4.dies = place
    if place == 9: step4.dies = 3                                # so that 88 is still unknown when the cash comes
    try: step4.pay(db, bank, shop, "88-1", 4290)
    except step4.Crash: pass
    if place == 9:
        step4.dies = 9
        try: step4.take_back(db, bank, shop, "88-1")
        except step4.Crash: pass
    state = lambda: (db.execute("SELECT state FROM slip").fetchone() or ["no line"])[0]
    before, at_bank = state(), bank.ask("88-1")
    step4.dies = 0                                               # it starts again
    step4.recover(db, bank, shop); step4.recover(db, bank, shop)
    entries = db.execute("SELECT COUNT(*) FROM entry").fetchone()[0]
    moved = sum(cents for _, cents in bank.file)
    assert (state(), moved, entries) in (("yes", 4290, 3), ("canceled", 0, 0), ("no line", 0, 0))
    print(f"{place:<2}{words:32}{before:9}{at_bank:12}{state():10}{entries:7}{shop.heard:6}")
