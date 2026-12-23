# Step 1: one sentence, laid on a table of everything that can happen
STATES = ["placed", "paid", "picking", "packed", "in the van", "delivered", "canceled", "returned"]
EVENTS = ["bank says yes", "picker starts", "label printed", "van leaves", "parcel at the door",
          "customer cancels", "bank says no", "shelf is empty", "address changes", "parcel comes back"]

# "Customers can cancel an order." In which states? The sentence doesn't say, so we write what we guess.
RULES = {("placed", "customer cancels"): "canceled"}

if __name__ == "__main__":
    cells = [(s, e) for e in EVENTS for s in STATES]
    print(len(STATES), "states x", len(EVENTS), "events =", len(cells), "cells")
    print("decided:", len(RULES), "  open:", len(cells) - len(RULES))
    print("open for 'customer cancels':", ", ".join(s for s in STATES if (s, "customer cancels") not in RULES))
