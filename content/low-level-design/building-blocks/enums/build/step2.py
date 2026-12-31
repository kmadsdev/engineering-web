# Step 2: the list becomes a type. A number without a name stops the program.
from enum import Enum

class Status(Enum):
    CREATED = 1
    PAID = 2
    FAILED = 3
    REFUNDED = 4
    EXPIRED = 5

def strict(number):
    return "HAND OUT the board" if Status(number) is Status.PAID else "keep the board"

if __name__ == "__main__":
    today = {7001: 6, 7002: 2, 7003: 4}         # payment: number of its status
    try:
        for payment, advice in [(p, strict(n)) for p, n in today.items()]:
            print(payment, advice)
    except ValueError as error:
        print("the app closes:", error)
        print("payments shown: 0 of", len(today))
