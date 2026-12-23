"""Step 1: one Order for everybody."""


class Order:
    def __init__(self, number, total_cents, weight_g):
        if not weight_g:                       # Goods asked for this rule
            raise ValueError("weight_g is empty")
        self.number = number
        self.total_cents = total_cents
        self.weight_g = weight_g


if __name__ == "__main__":
    for number, what, cents, grams in ((8412907, "shoe and 2 pairs of socks", 7900, 1600),
                                       (8412908, "gift card by mail", 5000, None)):
        try:
            Order(number, cents, grams)
            print(number, what + ": sold")
        except ValueError as error:
            print(number, what + ": NOT sold,", error)
