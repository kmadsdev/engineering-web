# Tax inside a price, and refunds that end at exactly the same tax. Run: python3 step4.py
def tax_inside(gross, percent):                         # 19 % inside 12990 = 12990 * 19 / 119, half goes up
    n, d = gross * percent, 100 + percent
    return (2 * n + d) // (2 * d)

class Payment:
    def __init__(self, captured, percent):
        self.captured, self.percent = captured, percent
        self.refunded = self.tax_back = 0               # running totals

    def refund(self, amount):
        if amount <= 0 or self.refunded + amount > self.captured:
            raise ValueError(f"only {self.captured - self.refunded} left, not {amount}")
        self.refunded += amount
        tax_now = tax_inside(self.refunded, self.percent)   # round the TOTAL that went back ...
        part = tax_now - self.tax_back                      # ... and book what's new
        self.tax_back = tax_now
        return part

if __name__ == "__main__":
    payment, alone = Payment(12990, 19), 0
    print("tax inside 12990:", tax_inside(12990, 19))
    for name, amount in (("mug", 2495), ("mug", 2495), ("teapot", 6500), ("tea", 1500)):
        part = payment.refund(amount)
        alone += tax_inside(amount, 19)
        print(f"{name:7} {amount:5}  tax back {part:5}  in all {payment.tax_back:5}  each one alone {alone:5}")
    try:
        payment.refund(1)
    except ValueError as error:
        print("one more cent:", error)
