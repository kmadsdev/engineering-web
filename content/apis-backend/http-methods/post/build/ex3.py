"""Exercise 3: ask before you send again. Run: python3 ex3.py"""
import http.client, threading
from step1 import FORM, REPRINT, send
from step4 import KnowsNumbers, shop_that_loses


class SlowShop(KnowsNumbers):
    def store(self, fields):
        self.server.arrived.set()
        self.server.go_on.wait(10)                           # the server is still busy with this order
        return super().store(fields)

    def created(self, number):
        super().created(number)
        self.server.stored.set()

    def do_GET(self):
        found = self.server.book.get(self.path.partition("/orders?mine=")[2])
        self.answer(200, f"order {found}" if found else "nothing under this number, so far")


shop = shop_that_loses(SlowShop, lose=1)
shop.arrived, shop.go_on, shop.stored = threading.Event(), threading.Event(), threading.Event()
line = http.client.HTTPConnection("127.0.0.1", shop.server_port, timeout=10)
line.request("POST", "/orders", REPRINT + "&mine=J-7", {"Content-Type": FORM})
assert shop.arrived.wait(10)
line.sock.settimeout(0.3)                                    # an impatient client
try:
    line.getresponse()
except OSError:
    print("POST /orders -> no answer in time")
line.close()
first = send(shop, "GET", "/orders?mine=J-7")[2]
shop.go_on.set()                                             # now the server finishes its work
assert shop.stored.wait(10)
second = send(shop, "GET", "/orders?mine=J-7")[2]
assert first.startswith("nothing") and second == "order 58391"
