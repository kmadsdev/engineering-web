# Exercise 1: a deposit, with a limit that also holds for new accounts.
import step3

class Account(step3.Account):
    LIMIT = 100_000                    # 1,000.00, one value for all accounts

    def __init__(self, number, balance, currency="EUR"):
        if balance > self.LIMIT:
            raise ValueError("a school account holds at most 1,000.00")
        super().__init__(number, balance, currency)

    def deposit(self, cents):
        if cents <= 0:
            raise ValueError("an amount is above zero")
        if not self._open or self._balance + cents > self.LIMIT:
            return False
        self._balance += cents
        return True

if __name__ == "__main__":
    ana = Account(1001, 10000)
    print("deposit 900.00:", ana.deposit(90000), ana.balance)
    print("one cent more: ", ana.deposit(1), ana.balance)
    ana.close()
    print("after closing: ", ana.deposit(500), ana.balance)
