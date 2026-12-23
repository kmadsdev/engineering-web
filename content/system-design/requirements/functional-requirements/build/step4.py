# Step 4: the order machine, and a fitting with examples that people wrote by hand.
# Run: python3 step4.py   or   step4.py without R14   or   step4.py wrong   or   step4.py unsigned
import sys
import step3

SIGNED = [f"R{n}" for n in range(1, 17)]           # the list that the product manager signed
EXAMPLES = [                                       # written from the sentences, not from the table
    ("R1", "placed", "bank says yes", "paid", "thank the customer"),
    ("R2", "paid", "picker starts", "picking", "show the shelf"),
    ("R3", "picking", "label printed", "packed", "print the label"),
    ("R4", "packed", "van leaves", "in the van", "mail the parcel number"),
    ("R5", "in the van", "parcel at the door", "delivered", "note the date"),
    ("R6", "picking", "customer cancels", "canceled", "give back what was paid"),
    ("R7", "packed", "customer cancels", "packed", "refuse, show the way back"),
    ("R8", "placed", "bank says no", "canceled", "tell the customer"),
    ("R9", "picking", "shelf is empty", "canceled", "give back what was paid"),
    ("R10", "in the van", "parcel comes back", "returned", "give back what was paid"),
    ("R11", "picking", "address changes", "picking", "store the new address"),
    ("R12", "packed", "address changes", "packed", "refuse, say why"),
    ("R13", "canceled", "customer cancels", "canceled", "nothing, it's old news"),
    ("R14", "canceled", "bank says yes", "canceled", "give back what was paid"),
    ("R15", "delivered", "customer cancels", "delivered", "refuse, show the return page"),
    ("R16", "packed", "bank says no", "packed", "put it on the list of the operations team")]

class Order:
    def __init__(self, cells, state="placed"):
        self.cells, self.state = cells, state
        self.paid, self.ordered = {}, 0            # payment number: euros. Refunds ordered so far, sent or not
    def happens(self, event, payment=None):
        new_money = payment is not None and payment not in self.paid
        if new_money:
            self.paid[payment] = 73
        number, self.state, action = self.cells[self.state, event]
        if number == "R13" and new_money:          # a new payment number isn't old news: money that no order waits for
            number, _, action = self.cells["canceled", "bank says yes"]
        keep = 0 if self.state in ("canceled", "returned") else 73
        back = sum(self.paid.values()) - self.ordered - keep if action == "give back what was paid" else 0
        self.ordered += back
        return number, action, back

if __name__ == "__main__":
    mode, left_out = (sys.argv + [""])[1], (sys.argv + ["", ""])[2]
    if mode == "wrong":                            # a slip of the finger: R7 cancels parcels that are packed
        step3.ALL["R7"] = (["packed", "in the van"], "customer cancels", "canceled", "give back what was paid")
    if mode == "unsigned":                         # somebody decided alone that picking needn't wait for the money
        step3.ALL["R17"] = (["placed"], "picker starts", "picking", "show the shelf")
    cells = step3.full(left_out)
    examples = [e for e in EXAMPLES if e[0] != left_out]    # whoever deletes a sentence deletes its example too
    failed = 0
    for number, state, event, new, action in examples:
        order = Order(cells, state)
        got = order.happens(event)[1] if (state, event) in cells else "no rule"
        if (order.state, got) != (new, action):
            failed += 1
            print(f"{number} FAILED: {state} / {event}: wanted {new}, got {order.state}, {got}")
    print(len(examples) - failed, "examples passed,", failed, "failed")
    for number in SIGNED:
        if number not in [e[0] for e in examples]:
            print("SIGNED, BUT NO EXAMPLE:", number)
    for number in sorted({rule[0] for rule in cells.values()} - set(SIGNED)):
        print("IN THE TABLE, BUT NOT SIGNED:", number)
    if mode in ("", "without"):
        for story in (["customer cancels", "bank says yes P1"], ["bank says yes P1", "customer cancels", "bank says yes P1"],
                      ["bank says yes P1", "bank says yes P2"]):
            order = Order(cells)
            print("One order:")
            for line in story:
                event, _, payment = line.partition(" P")
                number, action, back = order.happens(event, payment or None)
                print(f"  {line:17} -> {order.state:9} {number:4} {action}" + (f": {back} EUR" if "give" in action else ""))
