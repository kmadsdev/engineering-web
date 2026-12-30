"""Step 2: look at the envelope before you open it, and three kinds of answers. Run: python3 step2.py"""
import json, re
from step1 import FORM, REPRINT, Counter, Shop, parse_qsl, send

LARGEST = 10_000                                             # bytes. An order has about 50
SIZES = {"10x15": 50, "13x18": 80}                           # cents per print


class Refused(Exception):
    pass                                                     # carries a status and a sentence


class Careful(Counter):
    timeout = 10                                             # seconds of silence, then we close the line

    def do_POST(self):
        try:
            fields = self.read_body()
            work = {"/orders": self.order, "/posters/price": self.price, "/complaints": self.complaint}.get(self.path)
            if work is None:
                raise Refused(404, "nothing here takes a POST")
            work(fields)
        except Refused as no:
            self.answer(*no.args)

    def read_body(self):
        size = self.headers["Content-Length"] or ""
        if not re.fullmatch("[0-9]{1,15}", size):
            raise Refused(411, "say how long the body is")
        if int(size) > LARGEST:
            left = min(int(size), 100 * LARGEST)             # drop what's on its way, or our answer gets lost
            while left > 0 and (piece := self.rfile.read(min(left, LARGEST))):
                left -= len(piece)
            raise Refused(413, f"{LARGEST} bytes at most")
        kind = (self.headers["Content-Type"] or "").split(";")[0].strip().lower()     # read once, for everybody
        body = self.rfile.read(int(size))
        if len(body) < int(size):                            # the line broke: half an order is no order
            raise Refused(400, "the body broke off")
        try:
            fields = {FORM: lambda: dict(parse_qsl(body.decode())), "application/json": lambda: json.loads(body)}[kind]()
        except KeyError:
            raise Refused(415, f"can't read {kind or 'a body without a type'}")
        except (ValueError, RecursionError):                 # not UTF-8, not JSON, or 5,000 brackets deep
            raise Refused(400, "the body is damaged")
        if not isinstance(fields, dict):
            raise Refused(422, "fields with names, please")
        return {name: str(value) for name, value in fields.items()}

    def order(self, fields):
        if fields.get("size") not in SIZES or fields.get("copies", "1") not in list("123456789") or not fields.get("film", "").isdecimal():
            raise Refused(422, "which film, 10x15 or 13x18, and 1 to 9 copies?")
        self.created(self.store(fields))

    def store(self, fields):
        number = next(self.server.numbers)
        self.server.orders[number] = fields
        return number

    def created(self, number):                               # 201: it exists, here is its address
        self.answer(201, f"order {number}", Location=f"/orders/{number}")

    def price(self, fields):                                 # 200: a calculation, nothing is stored
        self.answer(200, "a poster costs 18 dollars")

    def complaint(self, fields):                             # 202: received, and nothing promised
        self.answer(202, "we'll look into it")


if __name__ == "__main__":
    shop = Shop(Careful)
    as_json = json.dumps(dict(parse_qsl(REPRINT)))
    print("--- three answers")
    send(shop, "POST", "/orders", REPRINT)
    send(shop, "POST", "/orders", as_json, "Application/JSON; charset=utf-8")
    send(shop, "POST", "/posters/price", "size=50x70")
    send(shop, "POST", "/complaints", "text=scratched")
    print("--- five refusals")
    send(shop, "POST", "/orders", b"x" * 20_000)
    send(shop, "POST", "/orders", "<film>58204</film>", "text/xml")
    send(shop, "POST", "/orders", as_json[:-9], "application/json")
    send(shop, "POST", "/orders", as_json.replace("10x15", "9x9"), "application/json")
    send(shop, "POST", "/order", REPRINT)
    print(len(shop.orders), "orders stored")
    assert len(shop.orders) == 2
