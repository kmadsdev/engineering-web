# Step 2: the form becomes a class. Every card gets its boxes from it.
class Account:
    def __init__(self, number, balance, currency="EUR"):
        self.number = number
        self.balance = balance
        self.currency = currency
        self.open = True

    def withdraw(self, cents):
        if cents > self.balance:
            return False
        self.balance -= cents
        return True

if __name__ == "__main__":
    ana, ben = Account(1001, 10000), Account(1002, 3000)
    ana.withdraw(3000)
    print("ana.withdraw(3000)          leaves", ana.balance)
    Account.withdraw(ana, 3000)        # the same call, written out
    print("Account.withdraw(ana, 3000) leaves", ana.balance)
    same = ana                         # a second name for the same card
    twin = Account(1001, ana.balance)  # another card with the same words on it
    print("same is ana:", same is ana, "| twin is ana:", twin is ana)
    same.withdraw(1000)
    print("after same.withdraw(1000): ana", ana.balance, "| twin", twin.balance)
