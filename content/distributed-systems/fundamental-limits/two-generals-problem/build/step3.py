# Step 3: stop looking for certainty. The service decides alone, and the terminal asks until it
# knows. Once with a new number on each try, once with the same number. Run: python3 step3.py
import random
LOSS = 0.10

def arrives():
    return random.random() >= LOSS

class Service:
    def __init__(self):
        self.ledger = {}                         # number of the payment -> amount

    def pay(self, number, amount):
        self.ledger.setdefault(number, amount)   # a number that is known changes nothing
        return "approved"

def purchase(service, customer, same_number):
    """Ask until an answer comes. Returns the number of tries."""
    tries = 0
    while True:
        tries += 1
        number = (customer, 1 if same_number else tries)
        if arrives():                            # the request
            answer = service.pay(number, 100)
            if arrives():                        # the reply
                return tries

if __name__ == "__main__":
    for same_number in (False, True):
        random.seed(805)
        service, customers = Service(), 10_000
        tries = sum(purchase(service, c, same_number) for c in range(customers))
        charges = [0] * customers
        for customer, _ in service.ledger:
            charges[customer] += 1
        print("same number on each try" if same_number else "new number on each try ",
              f"| tries {tries:,} | charged once {charges.count(1):,}",
              f"| more than once {sum(c > 1 for c in charges):,} | never {charges.count(0)}")
        if same_number:
            assert charges.count(1) == customers
