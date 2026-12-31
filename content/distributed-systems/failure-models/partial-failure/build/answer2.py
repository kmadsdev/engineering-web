# Exercise 2: the bank writes balance and book one after the other, and dies in between.
from step3 import NumberedBank

class HastyBank(NumberedBank):
    def debit(self, amount, number, order="", dies=False):
        if number in self.book:
            return self.book[number]
        steps = [lambda: setattr(self, "balance", self.balance - amount),
                 lambda: self.book.__setitem__(number, "receipt")]
        if order == "book first":
            steps.reverse()
        steps[0]()
        if dies:
            return None                      # the second step never happens
        steps[1]()
        return "receipt"

for order in ("balance first", "book first"):
    bank = HastyBank()
    bank.debit(100, 17, order, dies=True)
    print(f"{order:14} dies in between, second try: {bank.debit(100, 17, order)}, balance {bank.balance}")
