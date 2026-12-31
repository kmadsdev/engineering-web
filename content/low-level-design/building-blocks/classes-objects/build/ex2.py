# Exercise 2: money moves between two accounts, and none gets lost.
from ex1 import Account

class Bank:
    def __init__(self):
        self._accounts = {}

    def open(self, number, cents):
        if number in self._accounts:
            raise ValueError("this number is taken")
        self._accounts[number] = Account(number, cents)

    def transfer(self, source, target, cents):
        if source == target:
            return False
        a, b = self._accounts[source], self._accounts[target]
        if not a.withdraw(cents):
            return False
        if b.deposit(cents):
            return True
        a.deposit(cents)               # the target refused, so the money goes back
        return False

    def total(self):
        return sum(a.balance for a in self._accounts.values())

bank = Bank()
bank.open(1001, 10000)
bank.open(1002, 3000)
print("before:", bank.total())
print("Ana to Ben, 30.00: ", bank.transfer(1001, 1002, 3000), bank.total())
print("Ana to Ben, 300.00:", bank.transfer(1001, 1002, 30000), bank.total())
bank.open(1003, 99000)
print("Ana to Cleo, 20.00:", bank.transfer(1001, 1003, 2000), bank.total())
