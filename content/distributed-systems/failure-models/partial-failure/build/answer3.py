# Exercise 3: the bank forgets numbers after 7 days. An old request turns up on day 8.
from step3 import NumberedBank

KEEP = 7

class ForgetfulBank(NumberedBank):
    def __init__(self, strict):
        super().__init__()
        self.strict, self.born = strict, {}

    def take(self, today, sent_on, amount, number):
        for old in [n for n, day in self.born.items() if today - day > KEEP]:
            del self.book[old], self.born[old]
        if self.strict and not 0 <= today - sent_on <= KEEP:
            return "unknown: too old"        # older than the memory, so nobody can tell
        self.born.setdefault(number, sent_on)
        return self.debit(amount, number)

for strict in (False, True):
    bank = ForgetfulBank(strict)
    first = bank.take(0, 0, 100, 17)
    again = bank.take(8, 0, 100, 17)
    print(f"looks at the date: {strict!s:6} day 0: {first}, day 8: {again}, balance {bank.balance}")
