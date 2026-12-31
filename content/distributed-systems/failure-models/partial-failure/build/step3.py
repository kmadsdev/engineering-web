# Step 3: the request carries a number, and the bank keeps a book of the numbers it has answered.
from step1 import Bank, WORLDS, call

class NumberedBank(Bank):
    def __init__(self):
        super().__init__()
        self.book = {}                       # number -> (amount, the answer it got)

    def debit(self, amount, number):
        if number not in self.book:          # a real bank writes both in one transaction
            self.book[number] = (amount, super().debit(amount))
        booked, answer = self.book[number]
        return answer if booked == amount else "refused"

if __name__ == "__main__":
    print(f"{'first try':22}{'second try':12}balance")
    for world, name in WORLDS.items():
        bank = NumberedBank()
        call(bank, world, 100, 17)           # silence
        print(f"{name:22}{call(bank, 'fine', 100, 17):12}{bank.balance}")
