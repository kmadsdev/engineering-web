# Break it, twice. "both": the service also decides. If it hears no thanks, it takes the charge back.
# "forget": a reversal of an unknown payment leaves no mark. Run: python3 break1.py both
import random, sys
from step3 import Service
from step5 import Till, day

def both_decide(customers=10_000, loss=0.10):
    random.seed(805)
    arrives = lambda: random.random() >= loss
    service, shoes = Service(), set()
    for number in range(customers):
        while True:                              # the terminal asks until it knows, as in step 3
            if arrives():
                service.pay(number, 100)
                if arrives():
                    break
        shoes.add(number)                        # it was approved, so the customer gets the shoes
        if not arrives():                        # the thanks are lost ...
            del service.ledger[number]           # ... and the service decides too
    print(f"{customers:,} purchases | shoes without a charge: {len(shoes - set(service.ledger)):,}")

class Forgetful(Till):
    def reverse(self, number):
        if number in self.ledger:
            return super().reverse(number)
        return "reversed"                        # "nothing here", and no mark

if __name__ == "__main__":
    if sys.argv[1:] == ["both"]:
        both_decide()
    elif sys.argv[1:] == ["forget"]:
        day(Forgetful())
    else:
        sys.exit("say both or forget")
