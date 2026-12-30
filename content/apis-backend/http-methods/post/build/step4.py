"""Step 4: the answer gets lost, and a number of the customer's own. Run: python3 step4.py"""
import http.client, threading
from step1 import REPRINT, Shop, send
from step2 import Careful, Refused


class LosesAnswers(Careful):                                 # stores the order, then the line goes dead
    def created(self, number):
        if self.server.lose > 0:
            self.server.lose -= 1
            self.close_connection = True                     # leave without a word
            return
        super().created(number)


class KnowsNumbers(LosesAnswers):                            # the shop's book: own number -> order number
    def store(self, fields):
        mine = fields.get("mine")
        if not mine:
            return super().store(fields)
        with self.server.lock:                               # look and write in one step
            if mine not in self.server.book:
                self.server.book[mine] = super().store(fields)
        number = self.server.book[mine]
        if self.server.orders[number] != fields:
            raise Refused(422, f"{mine} is another order: /orders/{number}")
        return number


def shop_that_loses(counter, lose):
    shop = Shop(counter)
    shop.lose, shop.lock, shop.book = lose, threading.Lock(), {}
    return shop


def until_answered(shop, body, tries=5):
    for attempt in range(1, tries + 1):
        try:
            return send(shop, "POST", "/orders", body)
        except (http.client.HTTPException, OSError) as lost:
            print(f"POST /orders -> no answer ({type(lost).__name__}), attempt {attempt}")
    raise SystemExit("gave up, and still knows nothing")


if __name__ == "__main__":
    for title, counter, body, expected in (("no number", LosesAnswers, REPRINT, 2), ("own number J-7", KnowsNumbers, REPRINT + "&mine=J-7", 1)):
        print("---", title)
        shop = shop_that_loses(counter, lose=1)
        until_answered(shop, body)
        print("stored:", list(shop.orders))
        assert len(shop.orders) == expected
    print("--- the same number on another envelope")
    status, _, _ = send(shop, "POST", "/orders", REPRINT.replace("copies=1", "copies=3") + "&mine=J-7")
    assert status == 422 and len(shop.orders) == 1
