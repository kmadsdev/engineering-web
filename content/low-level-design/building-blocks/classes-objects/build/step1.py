# Step 1: a card is a dictionary, and everybody may write on it.
ana = {"number": 1001, "balance": 10000, "currency": "EUR", "open": True}    # money in cents
ben = {"number": 1002, "balance": 3000, "currency": "EUR", "open": True}

def withdraw(card, cents):
    if cents > card["balance"]:
        return False
    card["balance"] -= cents
    return True

print("Ana takes 30.00:", withdraw(ana, 3000), "-> balance", ana["balance"])
print("Ben takes 50.00:", withdraw(ben, 5000), "-> balance", ben["balance"])
ben["balance"] -= 5000                 # somebody writes on the card without asking
print("Ben by hand:    ", ben["balance"])
ben["balence"] = 3000                  # a typing mistake becomes a fifth box
print("Boxes on Ben's card:", len(ben), "- balance still", ben["balance"])
