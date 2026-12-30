"""Exercise 2: cancel twice, and print again twice. Run: python3 ex2.py"""
from step1 import REPRINT, Shop, send
from step2 import Careful, Refused


class Actions(Careful):
    def do_POST(self):
        _, place, number, *action = self.path.split("/") + [""] * 2
        order = self.server.orders.get(int(number)) if place == "orders" and number.isascii() and number.isdigit() else None
        if order is None:
            return super().do_POST()                         # /orders and the others, as before
        try:
            self.read_body()
            if action[0] == "cancel":
                if order.get("state") == "printed":
                    raise Refused(409, "too late, the prints are ready")
                order["state"] = "canceled"                  # a second time it's canceled already
            elif action[0] == "print-again":
                if order.get("state") == "canceled":
                    raise Refused(409, "this order is canceled")
                order["sets"] = order.get("sets", 1) + 1     # a second time there's one set more
            else:
                raise Refused(404, "no such action")
            self.answer(200, f"order {number}: {order.get('state', 'open')}, {order.get('sets', 1)} set(s)")
        except Refused as no:
            self.answer(*no.args)


shop = Shop(Actions)
for action in ("print-again", "print-again", "cancel", "cancel"):
    if not shop.orders:
        send(shop, "POST", "/orders", REPRINT)
    send(shop, "POST", f"/orders/58391/{action}", "")
assert shop.orders[58391]["sets"] == 3 and shop.orders[58391]["state"] == "canceled"
