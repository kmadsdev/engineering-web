"""What the field payment_id can say once an order has two payments, and what four old programs make of it.
Run: python3 clients.py"""
PAYMENTS = {"P1": 5000, "P2": 7990}                  # 50.00 and 79.90 EUR
TOTAL = 12990
class Lenient(dict):                                 # a missing field reads as "no value", without an error
    def __missing__(self, name):
        return None

CHOICES = {"first":   {"payment_id": "P1"},          # stays at the first payment for good
           "last":    {"payment_id": "P2"},          # moves on with each payment
           "null":    {"payment_id": None},          # "can't say it in one word"
           "removed": {},                            # the field is gone, and the program insists on it
           "removed, lenient reader": Lenient()}     # gone too, but the program reads on: .get(), JavaScript, Go

def bookkeeping(order):                              # books what the payment says as income of the order
    booked = PAYMENTS[order["payment_id"]]
    return "right" if booked == TOTAL else f"SILENT: books {booked / 100:.2f}, {(TOTAL - booked) / 100:.2f} missing"

def refund(order):                                   # gives the whole price back, on this payment
    if TOTAL > PAYMENTS[order["payment_id"]]:
        raise ValueError("Orchard answers 422, more than was paid")
    return "right"

def reminder(order):                                 # no payment yet? Then a letter to the customer
    return "SILENT: reminds a customer who paid" if order["payment_id"] is None else "right"

def statement(order):                                # looks up which order the bank's line for P2 belongs to
    if order["payment_id"] != "P2":
        raise LookupError("P2 unknown, a person looks")
    return "right"

def run(program, order):
    try:
        return program(order)
    except (KeyError, ValueError, LookupError) as problem:
        return "stops: " + (str(problem) if not isinstance(problem, KeyError) else "error in the program")

PROGRAMS = (bookkeeping, refund, reminder, statement)
if __name__ == "__main__":
    for choice, field in CHOICES.items():
        print(f"payment_id {choice}")
        for program in PROGRAMS:
            print(f"    {program.__name__:<12} {run(program, field)}")
    result = {c: [run(p, f).split(":")[0] for p in PROGRAMS] for c, f in CHOICES.items()}
    assert result["first"] == ["SILENT", "stops", "right", "stops"]
    assert result["last"] == ["SILENT", "stops", "right", "right"]
    assert result["null"] == ["stops", "stops", "SILENT", "stops"]
    assert result["removed"] == ["stops"] * 4
    assert result["removed, lenient reader"] == result["null"]
    orders, split = 2_000_000, 0.02                  # a day at Orchard, and the share that's paid in parts
    print(f"orders a day on which an old program can go wrong: {orders * split:,.0f} (first, last, null), {orders:,} (removed)")
