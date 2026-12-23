"""Step 2: each context has its own class, and a note goes from one to the other."""
from collections import namedtuple

# ---- Buying: an order is a promise to a customer
Order = namedtuple("Order", "number lines total_cents deliver_to")   # line = (product, quantity, cents each)


def placed(order):                             # the note that Buying hands out
    return {"order": order.number, "total_cents": order.total_cents, "deliver_to": order.deliver_to,
            "lines": [{"product": p, "quantity": q, "each_cents": c} for p, q, c in order.lines]}


# ---- Goods: an order is a box with a weight and an address
Parcel = namedtuple("Parcel", "number pieces grams address")
GRAMS = {31007: 900, 88: 290, 500: 0}          # shoe, socks, gift card: Goods weighs its own products
CARTON = 120


def parcel_from(note):                         # the translator, and it belongs to Goods
    grams = sum(GRAMS[line["product"]] * line["quantity"] for line in note["lines"])
    if grams == 0:
        return None                            # nothing to pack
    pieces = sum(line["quantity"] for line in note["lines"])
    return Parcel(note["order"], pieces, grams + CARTON, note["deliver_to"])


SHOE = Order(8412907, [(31007, 1, 4900), (88, 2, 1500)], 7900, "Lindenstr. 12, Bremen")
CARD = Order(8412908, [(500, 1, 5000)], 5000, None)

if __name__ == "__main__":
    for order in (SHOE, CARD):
        print("Buying:", order.number, "sold for", order.total_cents, "cents")
        print("Goods: ", parcel_from(placed(order)) or "nothing to pack")
