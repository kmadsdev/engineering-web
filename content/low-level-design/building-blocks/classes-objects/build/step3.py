# Step 3: the rule moves in. No method leaves a card that breaks it.
class Account:
    def __init__(self, number, balance, currency="EUR"):
        if balance < 0:
            raise ValueError("a new account can't start below zero")
        self._number, self._balance = number, balance
        self._currency, self._open = currency, True

    @property
    def balance(self):                 # reading is allowed, writing isn't
        return self._balance

    def withdraw(self, cents):
        if cents <= 0:
            raise ValueError("an amount is above zero")
        if cents > self._balance:
            return False
        self._balance -= cents
        return True

    def close(self):                   # pays out the rest, so closed means zero
        rest, self._balance, self._open = self._balance, 0, False
        return rest

def attempt(words, action):
    try:
        print(f"{words:28}", action())
    except (ValueError, AttributeError) as error:
        print(f"{words:28}", type(error).__name__)

if __name__ == "__main__":
    ben = Account(1002, 3000)
    attempt("withdraw 50.00", lambda: ben.withdraw(5000))
    attempt("withdraw -50.00", lambda: ben.withdraw(-5000))
    attempt("ben.balance = -2000", lambda: setattr(ben, "balance", -2000))
    attempt("new account with -20.00", lambda: Account(1003, -2000))
    attempt("close pays out", ben.close)
    attempt("withdraw 0.01 after closing", lambda: ben.withdraw(1))
    print("balance at the end          ", ben.balance)
