"""Step 3: a page with a form, and what "reload" does. Run: python3 step3.py, or python3 step3.py serve"""
import html, sys, time
from step1 import REPRINT, Shop, send
from step2 import Careful

PAGE = """<!doctype html><title>%s</title>
<h1>Photo shop</h1><form method="post" action="/orders">Film <input name="film" value="58204">
<select name="size"><option>10x15<option>13x18</select> <button>Send the order</button></form>"""


class AnswersWithPage(Careful):                              # the page is the answer to the POST
    def do_GET(self):
        number = self.path.rsplit("/", 1)[-1]
        if self.path == "/":
            return self.page(200, "Order prints")
        order = {str(n): order for n, order in self.server.orders.items()}.get(number)
        if not order:
            return self.page(404, "No such order")
        self.page(200, f"Order {number}, film {order['film']}")

    def page(self, status, title):
        self.answer(status, PAGE % html.escape(title), **{"Content-Type": "text/html; charset=utf-8"})

    def created(self, number):
        self.page(200, f"Thank you! Order {number}")


class AnswersWithRedirect(AnswersWithPage):                  # Post/Redirect/Get
    def created(self, number):
        self.answer(303, "", Location=f"/orders/{number}")


class Browser:                                               # remembers the request behind the page on the screen
    def __init__(self, shop):
        self.shop = shop

    def open(self, method, path, body=None):
        self.last = (method, path, body)
        status, where, text = send(self.shop, method, path, body)
        if status == 303:
            self.open("GET", where)                          # a 303 is always followed with a GET

    def reload(self):
        print("   reload:", end=" ")
        self.open(*self.last)


if __name__ == "__main__":
    if sys.argv[1:] == ["serve"]:
        shops = [Shop(AnswersWithPage), Shop(AnswersWithRedirect)]
        print("open in a browser, send the form, then press reload. Ctrl+C ends it")
        print(f"page as the answer: http://127.0.0.1:{shops[0].server_port}/   redirect: http://127.0.0.1:{shops[1].server_port}/")
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            sys.exit()
    for counter, expected in ((AnswersWithPage, 2), (AnswersWithRedirect, 1)):
        print("---", counter.__name__)
        shop = Shop(counter)
        browser = Browser(shop)
        browser.open("POST", "/orders", REPRINT)
        browser.reload()
        print("  ", len(shop.orders), "order(s) stored")
        assert len(shop.orders) == expected
