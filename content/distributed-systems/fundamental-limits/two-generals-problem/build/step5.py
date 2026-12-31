# Step 5: call it off. After 5 silent tries the terminal gives up and takes the payment back. The
# reversal is a message too, so it is repeated until it is answered. Run: python3 step5.py
import random
from step3 import Service

class Till(Service):
    def __init__(self):
        super().__init__()
        self.reversed = set()

    def pay(self, number, amount):
        if number in self.reversed:              # a late payment meets the mark
            return "reversed"
        return super().pay(number, amount)

    def reverse(self, number):
        self.reversed.add(number)                # leave the mark, even if nothing is there yet
        self.ledger.pop(number, None)
        return "reversed"

def purchase(service, number, loss, late):
    """Returns what the terminal believes. `late` collects requests that are stuck on the way."""
    arrives = lambda: random.random() >= loss
    for _ in range(5):
        if arrives():
            if service.pay(number, 100) == "approved" and arrives():
                return "approved"
        elif random.random() < 0.5:              # half of the lost ones are only late
            late.append(number)
    while True:                                  # give up, and say so until somebody answers
        if arrives() and service.reverse(number) == "reversed" and arrives():
            return "reversed"

def day(service, customers=20_000, loss=0.40):
    random.seed(805)
    late = []
    believes = [purchase(service, n, loss, late) for n in range(customers)]
    for number in late:                          # in the evening the stuck requests turn up
        service.pay(number, 100)
    print("approved", f"{believes.count('approved'):,}", "| reversed", f"{believes.count('reversed'):,}",
          "| late requests", f"{len(late):,}")
    free = sum(b == "approved" and n not in service.ledger for n, b in enumerate(believes))
    paid = sum(b == "reversed" and n in service.ledger for n, b in enumerate(believes))
    print("shoes without a charge:", free, "| charges without shoes:", paid)
    return free, paid

if __name__ == "__main__":
    assert day(Till()) == (0, 0)
