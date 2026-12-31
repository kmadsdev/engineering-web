# Step 1: the price of one cake pan, once in pencil and once in ink.
from dataclasses import dataclass, replace

class PencilPrice:                      # everybody may write on it
    def __init__(self, cents, currency, label):
        self.cents, self.currency, self.label = cents, currency, label

@dataclass(frozen=True)                 # ink: no field can be set again
class Price:
    cents: int
    currency: str
    label: str

    def __post_init__(self):            # looked at once, true for ever
        if type(self.cents) is not int or self.cents < 0:
            raise ValueError(f"not a number of cents: {self.cents!r}")

    def reduced(self, percent, label):  # a change is a new price
        if type(percent) is not int or not 0 <= percent <= 100:
            raise ValueError(f"not a percentage: {percent!r}")
        cents = (self.cents * (100 - percent) + 50) // 100      # whole cents, half a cent goes up
        return replace(self, cents=cents, label=label)

if __name__ == "__main__":
    number3 = Price(1999, "EUR", "regular")
    number4 = number3.reduced(10, "birthday week")
    print(number3)
    print(number4)
    print("the same currency object in both:", number3.currency is number4.currency)
    try:
        number3.cents = 1799
    except AttributeError as error:
        print("writing on number 3:", type(error).__name__, "-", error)
