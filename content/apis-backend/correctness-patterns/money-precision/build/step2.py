# An amount that knows its currency. Run: python3 step2.py
from dataclasses import dataclass

DIGITS = {"EUR": 2, "USD": 2, "JPY": 0, "KWD": 3}      # digits behind the point, from ISO 4217

@dataclass(frozen=True)                                # frozen: nobody can change an amount later
class Money:
    minor: int                                         # 12990
    currency: str                                      # "EUR"

    @classmethod
    def parse(cls, text, currency):                    # "129.90" -> 12990, without a float
        digits = DIGITS[currency]
        whole, _, part = text.partition(".")
        if not (whole + part).isdecimal() or len(part) > digits:
            raise ValueError(f"{text} is not an amount in {currency}")
        return cls(int(whole + part.ljust(digits, "0")), currency)

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError(f"can't add {self.currency} and {other.currency}")
        return Money(self.minor + other.minor, self.currency)

    def __str__(self):
        digits = DIGITS[self.currency]
        sign, n = "-" * (self.minor < 0), str(abs(self.minor)).rjust(digits + 1, "0")
        return f"{sign}{n[:-digits]}.{n[-digits:]} {self.currency}" if digits else f"{sign}{n} {self.currency}"

if __name__ == "__main__":
    mugs, teapot, tea = (Money.parse(t, "EUR") for t in ("49.90", "65.00", "15.00"))
    total = mugs + teapot + tea
    print("total:", total, "stored as", total.minor)
    for currency in ("EUR", "JPY", "KWD"):
        print("12990 minor units are", Money(12990, currency))
    for wrong in (lambda: total + Money(500, "USD"), lambda: Money.parse("500.00", "JPY"), lambda: Money.parse("1.234,50", "EUR")):
        try:
            wrong()
        except ValueError as error:
            print("refused:", error)
